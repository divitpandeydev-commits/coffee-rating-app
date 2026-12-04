# Coffee Rating Application — VirtualWorks Task 4

An application that displays a list of coffees where users can vote
using a button. Each click updates a vote count stored in a SQLite
database, so votes persist across restarts. This task introduces
database updates and backend logic handling.

## How it works

- Frontend: a list (`templates/index.html`) with one Vote button per
  coffee. It submits with `POST` to `/vote` with the coffee's id.
- Backend: Flask (`app.py`) + SQLite (`coffee.db`):
  - `GET /` — shows all coffees, most-voted first, with their vote counts
  - `POST /vote` — adds 1 to that coffee's stored vote count (`UPDATE
    coffees SET votes = votes + 1 WHERE id = ?`)
- The `coffees` table is created and seeded with six coffees on first
  run (Espresso, Cappuccino, Latte, Mocha, Americano, Cold Brew).
- An invalid coffee id is rejected with a 400 page and the message
  "That coffee does not exist, so no vote was counted." — no vote is
  changed.

## Run it

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
```

Then open http://127.0.0.1:5000 in a browser.

## Files

- `app.py` — Flask backend, SQLite storage, vote handling
- `templates/index.html` — the coffee list with Vote buttons
- `static/style.css` — styling for the list and buttons
- `requirements.txt` — Flask dependency
- `coffee.db` — created on first run; ignored by git (see `.gitignore`)

## Submitting to VirtualWorks

Push this folder to a GitHub repo and submit that repo link in the
VirtualWorks workspace under Task 4, "Coffee Rating Application".
(A video walkthrough link is also accepted instead.)
