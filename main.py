from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from Handlers import Login_handler, DB_connection_handler
import secrets
import sqlite3
import time


app = FastAPI(title="Bookie API")


# Allow the local frontend to communicate with the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Temporary in-memory storage. These reset when the API restarts.
pending_logins = {}
active_sessions = {}

OTP_EXPIRY_SECONDS = 300
MAX_OTP_ATTEMPTS = 5


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class OTPRequest(BaseModel):
    challenge_id: str
    otp: str


def get_db_connection():
    """Open a connection to the existing Bookie SQLite database."""
    conn = DB_connection_handler.connect_db()
    conn.row_factory = sqlite3.Row
    return conn


def get_logged_in_member(authorization: str | None):
    """Resolve the member associated with the temporary bearer token."""
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Please log in to access your member information.",
        )

    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(
            status_code=401,
            detail="A valid bearer token is required.",
        )

    session = active_sessions.get(token)
    if session is None:
        raise HTTPException(
            status_code=401,
            detail="Your session is invalid or has expired. Please log in again.",
        )

    return session


@app.get("/")
def home():
    return {"message": "Welcome to the Bookie API"}


@app.post("/login")
def login(request: LoginRequest):
    result = Login_handler.LOGIN(str(request.email), request.password)

    if not result["success"]:
        raise HTTPException(status_code=401, detail=result["message"])

    challenge_id = secrets.token_urlsafe(32)

    pending_logins[challenge_id] = {
        "member_id": result["member_id"],
        "email": result["email"],
        "otp": result["otp"],
        "expires_at": time.time() + OTP_EXPIRY_SECONDS,
        "attempts": 0,
    }

    return {
        "success": True,
        "message": "Verification code sent to your email.",
        "challenge_id": challenge_id,
    }


@app.post("/verify-login-otp")
def verify_login_otp(request: OTPRequest):
    challenge = pending_logins.get(request.challenge_id)

    if challenge is None:
        raise HTTPException(
            status_code=400,
            detail="Login request not found. Please log in again.",
        )

    if time.time() > challenge["expires_at"]:
        del pending_logins[request.challenge_id]
        raise HTTPException(
            status_code=400,
            detail="OTP expired. Please log in again.",
        )

    if challenge["attempts"] >= MAX_OTP_ATTEMPTS:
        del pending_logins[request.challenge_id]
        raise HTTPException(
            status_code=400,
            detail="Too many incorrect attempts. Please log in again.",
        )

    if not secrets.compare_digest(request.otp, challenge["otp"]):
        challenge["attempts"] += 1
        if challenge["attempts"] >= MAX_OTP_ATTEMPTS:
            del pending_logins[request.challenge_id]
        raise HTTPException(status_code=400, detail="Incorrect OTP.")

    member_id = challenge["member_id"]
    email = challenge["email"]
    del pending_logins[request.challenge_id]

    access_token = secrets.token_urlsafe(32)
    active_sessions[access_token] = {
        "member_id": member_id,
        "email": email,
    }

    return {
        "success": True,
        "message": "OTP verified. Welcome back!",
        "access_token": access_token,
        "token_type": "bearer",
        "member_id": member_id,
        "email": email,
    }


@app.get("/books")
def get_books():
    """Return every book for the catalogue page."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT book_id, book_name, book_author, book_category, is_rented
            FROM books
            ORDER BY book_id
            """
        )
        return [dict(row) for row in cursor.fetchall()]
    except sqlite3.Error:
        raise HTTPException(
            status_code=500,
            detail="Could not load the book catalogue.",
        )
    finally:
        conn.close()


@app.get("/members/me")
def get_my_member_card(authorization: str | None = Header(default=None)):
    """Return the profile and current rental information for the logged-in member."""
    session = get_logged_in_member(authorization)
    member_id = session["member_id"]

    conn = get_db_connection()
    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT member_id, firstname, lastname, email, join_date
            FROM members
            WHERE member_id = ?
            """,
            (member_id,),
        )
        member = cursor.fetchone()

        if member is None:
            raise HTTPException(status_code=404, detail="Member account not found.")

        cursor.execute(
            """
            SELECT COUNT(*) AS active_rentals_count
            FROM rented_books
            WHERE rented_by = ? AND is_returned = 0
            """,
            (member_id,),
        )
        rental_count = cursor.fetchone()["active_rentals_count"]

        cursor.execute(
            """
            SELECT b.book_name, b.book_author
            FROM rented_books AS rb
            JOIN books AS b ON b.book_id = rb.rented_book
            WHERE rb.rented_by = ? AND rb.is_returned = 0
            ORDER BY rb.rent_date DESC, rb.rent_id DESC
            LIMIT 1
            """,
            (member_id,),
        )
        reading_row = cursor.fetchone()

        currently_reading = (
            {
                "book_name": reading_row["book_name"],
                "book_author": reading_row["book_author"],
            }
            if reading_row
            else None
        )

        return {
            "member_id": member["member_id"],
            "firstname": member["firstname"],
            "lastname": member["lastname"],
            "email": member["email"],
            "join_date": member["join_date"],
            "currently_reading": currently_reading,
            "active_rentals_count": rental_count,
        }
    except sqlite3.Error:
        raise HTTPException(
            status_code=500,
            detail="Could not load your member card.",
        )
    finally:
        conn.close()


@app.post("/logout")
def logout(authorization: str | None = Header(default=None)):
    """Invalidate the current in-memory login token."""
    if not authorization:
        return {"success": True, "message": "Signed out."}

    scheme, _, token = authorization.partition(" ")
    if scheme.lower() == "bearer" and token:
        active_sessions.pop(token, None)

    return {"success": True, "message": "Signed out."}


@app.post("/books/{book_id}/rent")
def rent_book(
    book_id: int,
    authorization: str | None = Header(default=None),
):
    """Rent an available book for the currently authenticated member."""
    session = get_logged_in_member(authorization)
    member_id = session["member_id"]

    from datetime import date

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT book_id, is_rented FROM books WHERE book_id = ?",
            (book_id,),
        )
        book = cursor.fetchone()

        if book is None:
            raise HTTPException(status_code=404, detail="Book not found.")

        if int(book["is_rented"] or 0) == 1:
            raise HTTPException(status_code=409, detail="This book is already on loan.")

        cursor.execute(
            """
            SELECT COUNT(*) AS active_count
            FROM rented_books
            WHERE rented_by = ? AND is_returned = 0
            """,
            (member_id,),
        )
        if cursor.fetchone()["active_count"] >= 5:
            raise HTTPException(
                status_code=400,
                detail="You have reached the maximum of 5 active rentals.",
            )

        cursor.execute(
            """
            INSERT INTO rented_books
                (rented_book, rented_by, rent_date, is_returned)
            VALUES (?, ?, ?, 0)
            """,
            (book_id, member_id, date.today().isoformat()),
        )
        cursor.execute(
            "UPDATE books SET is_rented = 1 WHERE book_id = ?",
            (book_id,),
        )
        conn.commit()

        return {
            "success": True,
            "message": "Book rented successfully.",
            "book_id": book_id,
            "member_id": member_id,
        }
    except HTTPException:
        conn.rollback()
        raise
    except sqlite3.Error:
        conn.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not rent this book. Please try again.",
        )
    finally:
        conn.close()
