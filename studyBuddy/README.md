# StudyBuddy (1st Phase) — Auth & Dashboard UI

Implementation of **Phase 1**:
- **Backend:** FastAPI with MongoDB for authentication only (**Sign Up** and **Log In**).
- **Frontend:** Flet application implementing authentication and the **exact Soft UI Dashboard** from the reference mockup.
- **Interactivity:** The dashboard is dynamic, clickable, and responsive — every button stays on the dashboard with in-place feedback (no external links / broken route transitions).
- **Database:** Uses MongoDB (`motor` / `pymongo`) with an automatic fallback repository so you do **not** need to install or run a local MongoDB instance.

---

## Folder Structure

```
1st_phase/
├── backend/
│   ├── app/
│   │   ├── config.py         # App configuration & JWT settings
│   │   ├── database.py       # MongoDB connection with auto fallback
│   │   ├── security.py       # Bcrypt password hashing & PyJWT tokens
│   │   ├── schemas.py        # Pydantic v2 validation models
│   │   ├── auth_router.py    # /api/auth/signup, /api/auth/login, /api/auth/me
│   │   └── main.py           # FastAPI application entry point
│   └── requirements.txt      # Backend dependencies
├── frontend/
│   ├── theme.py              # Soft UI colors, cards, pills & shadows
│   ├── api_client.py         # Async HTTP client for auth endpoints
│   ├── auth_view.py          # Flet Sign Up & Log In view
│   ├── dashboard_view.py     # Pixel-accurate Soft UI Dashboard
│   ├── main.py               # Flet frontend application entry point
│   └── requirements.txt      # Frontend dependencies
└── README.md
```

---

## How to Run Separately

### Terminal 1 — Backend (FastAPI)
```bash
cd 1st_phase/backend/app
uvicorn main:app --reload
```
* Backend runs at: `http://127.0.0.1:8000`
* Swagger docs: `http://127.0.0.1:8000/docs`

---

### Terminal 2 — Frontend (Flet)
```bash
cd 1st_phase/frontend
python main.py
```
* Opens the Flet application with the Log In / Sign Up view.
* Create a new account using the **Sign Up** tab, or log in with your credentials.
* After authenticating, your personalized Soft UI Dashboard is displayed.
