# Team Availability Tracker

A responsive team dashboard built with **Python Flask, SQLite, HTML, CSS, and JavaScript**. Team members can update their availability, and each change is saved in the database.

## Features

- SQLite `members` table with 8 sample team members
- `GET /members` endpoint to retrieve members and availability count
- `PATCH /members/<id>` endpoint to update a member's availability
- Green cards for available members and grey cards for unavailable members
- Dashboard count of currently available members
- UI changes only after the server confirms an update
- Failed updates revert the toggle and display an error message
- Responsive desktop and phone layouts
- Saved status remains after refreshing the page

## Project structure

```text
Team-Availability-Tracker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

## Setup and run

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser. On first run, the SQLite database and sample members are created automatically.

## API

### Get all members

`GET /members`

Example response:

```json
{
  "members": [
    {
      "id": 1,
      "name": "Aarav Kumar",
      "role": "Frontend Developer",
      "available": true
    }
  ],
  "available_count": 5
}
```

### Update availability

`PATCH /members/1`

Request body:

```json
{
  "available": false
}
```

The endpoint returns the updated member after saving it. The `available` value must be a JSON boolean (`true` or `false`).

## Screenshots

Add your own screenshots after running the app:

- **Desktop dashboard:** `screenshots/desktop.png`
- **Phone dashboard:** `screenshots/mobile.png`

Create a `screenshots` folder in the repository and place the screenshots there. You can capture the desktop view from your laptop and the phone view from your mobile browser.

## Validation checklist

- [ ] Dashboard loads all members
- [ ] Toggle updates availability after server response
- [ ] Failed request reverts toggle and shows an error
- [ ] Available-member count updates correctly
- [ ] Refresh keeps the saved availability states
- [ ] Layout works on desktop and phone
- [ ] README includes desktop and mobile screenshots
