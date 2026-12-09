import os

from dotenv import load_dotenv

from Handlers import DB_connection_handler

conn = DB_connection_handler.connect_db()
cursor = conn.cursor()

def GET_ALL_BOOKS():
        cursor.execute("SELECT * FROM books_view")
        books = cursor.fetchall()
        return books

def GET_BOOK(book_name):
    cursor.execute(
        "SELECT * FROM books_view WHERE book_name LIKE ?",
        (f"%{book_name}%",)
    )
    book = cursor.fetchall()

    if book:
        return book
    else:
        book = "Book not found"
        return book

def RENT_BOOK(book_id, member_id, rent_date):

    cursor.execute(
        "SELECT rent_id FROM rented_books WHERE rented_book = ?",
        (book_id,)
    )

    rental = cursor.fetchone()

    try:
        if rental:
            cursor.execute(
                """
                UPDATE rented_books
                SET rented_by = ?,
                    rent_date = ?,
                    is_returned = 0,
                    return_date = NULL
                WHERE rent_id = ?
                """,
                (member_id, rent_date, rental[0])
            )

        else:
            cursor.execute(
                """
                INSERT INTO rented_books
                (rented_book, rented_by, rent_date, is_returned)
                VALUES (?, ?, ?, 0)
                """,
                (book_id, member_id, rent_date)
            )

        cursor.execute(
            "UPDATE books SET is_rented = 1 WHERE book_id = ?",
            (book_id,)
        )

        conn.commit()
        return "Book rented successfully!"

    except Exception as e:
        conn.rollback()
        return f"Rental failed: {e}"

def RETURN_BOOK(book_id, return_date):

    cursor.execute(
        """
        SELECT rent_id
        FROM rented_books
        WHERE rented_book = ?
        AND is_returned = 0
        """,
        (book_id,)
    )

    rental = cursor.fetchone()

    if rental is None:
        return "No active rental found for this book."

    try:
        cursor.execute(
            """
            UPDATE rented_books
            SET is_returned = 1,
                return_date = ?
            WHERE rent_id = ?
            """,
            (return_date, rental[0])
        )

        cursor.execute(
            """
            UPDATE books
            SET is_rented = 0
            WHERE book_id = ?
            """,
            (book_id,)
        )

        conn.commit()

        return "Book returned successfully!"

    except Exception as e:
        conn.rollback()
        return f"Return failed: {e}"