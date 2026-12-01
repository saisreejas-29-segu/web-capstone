# Little Loop — Coding Tutor

A full-stack coding tutor capstone: responsive HTML/CSS/JavaScript frontend, Flask API, and SQLite database. Learners can register, explore short learning paths, save tutor conversations, and track lesson progress.

## Run locally

Requires Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). The app creates `coding_tutor.db` automatically. Set a persistent `SECRET_KEY` before deploying; otherwise a fresh key is generated on each server start and signs out existing sessions after a restart.

## Enable live AI tutoring

Without an API key the app runs in local demo mode, with guided replies for common beginner questions. To enable open-ended AI tutor replies:

1. Copy `.env.example` to `.env`.
2. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/app/apikey) and paste it after `GEMINI_API_KEY=` in `.env`.
3. Replace the example `SECRET_KEY` with a long random secret.
4. Restart the server.

The app loads `.env` automatically. The key stays on the server and is never sent to the browser. Optionally set `GEMINI_MODEL` (defaults to `gemini-2.5-flash`). You can also configure these as environment variables in your hosting provider. `DATABASE_PATH` can point to a persistent SQLite file, and `COOKIE_SECURE=true` enables secure session cookies when serving over HTTPS.

Alternatively, set the variables in PowerShell before starting:

```powershell
$env:GEMINI_API_KEY = "your-key"
$env:SECRET_KEY = "a-long-random-secret"
python app.py
```

## Deploy

The included `gunicorn` dependency can serve the app on a Linux host:

```sh
gunicorn app:app
```

Configure `SECRET_KEY`, `GEMINI_API_KEY`, and `DATABASE_PATH` in the hosting provider's environment settings. Use persistent storage for the SQLite database. For multi-instance or higher-traffic hosting, replace SQLite with a managed database.

## Test

```powershell
python -m unittest discover -s tests -v
```

## API overview

- `POST /api/register`, `POST /api/login`, `POST /api/logout`
- `GET /api/me`, `GET /api/dashboard`
- `POST /api/conversations`, `GET /api/conversations/<id>`
- `POST /api/chat`, `POST /api/progress`

Mutating endpoints require the session CSRF token in the `X-CSRF-Token` header. User passwords are hashed, and database queries are parameterized.
