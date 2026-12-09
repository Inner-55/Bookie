# Bookie — Rent-enabled catalogue

Replace your existing `frontend` folder with this package's `frontend` folder, and replace the project-root `main.py` with this package's `main.py`.

The catalogue now:
- Loads books from `GET /books`.
- Displays illustrated, clickable book covers.
- Opens a detail panel when a book is selected.
- Offers **Rent this book** for available titles.
- Saves rentals through `POST /books/{book_id}/rent` into the existing `rented_books` table and updates `books.is_rented`.
- Does not include an Add Book button or add-book form.

No database schema changes are made. The rental endpoint uses the existing `return_date` column only indirectly (it is not modified when renting).

After replacing files, restart FastAPI from the project root:
`python -m uvicorn main:app --reload`

Keep the frontend server running, sign in again after the API restart, then hard-refresh the catalogue with Ctrl+Shift+R.
