# Coffee Rating Application

A full-stack voting application built with **Python (Flask)**, **SQLite**, and **HTML/CSS/Vanilla JS**. Displays a menu of coffee items where users can vote via a button, triggering a backend database update (`UPDATE`) and dynamically updating the live vote count and leaderboard order.

## Tech Stack
- **Backend:** Python, Flask
- **Database:** SQLite (`coffee.db`, auto-created and seeded on first run)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch` API)

## How to Run Locally
1. Extract this folder and open a terminal inside `coffee-rating-app`.
2. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## API Endpoints
- **`GET /api/coffees`** — Fetches all coffee items sorted by highest votes first.
- **`POST /api/coffees/<id>/vote`** — Increments the vote count for the selected coffee in SQLite (`votes = votes + 1`) and returns the updated item.
- **`POST /api/coffees`** — Optional endpoint to add a new coffee blend to the menu.
