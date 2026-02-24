# Personal Trainer App

## Overview
Personal Trainer App is a cross-platform fitness app (Android, iOS, Web) with a Python FastAPI backend and an Expo (React Native) frontend. It creates 2-40 week training plans using AI, tracks daily workouts, and syncs performance from Garmin and Apple Health.

## Features
- **AI workout plans** for Running, Triathlon, Duathlon, Cycling, and Lifting.
- **User profiles** with height, weight, age, training days, long days, and latest race performance.
- **Multiple plans** with status filters and plan detail view.
- **Garmin + Apple Health sync** and workout completion updates.
- **Dashboard** showing today’s workout and active plans.

## Project Structure
```
personal-trainer-app
├── backend
│   ├── app
│   │   ├── api
│   │   │   └── routes
│   │   │       ├── auth.py
│   │   │       ├── profiles.py
│   │   │       ├── workouts.py
│   │   │       └── integrations.py
│   │   ├── core
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── db
│   │   │   ├── base.py
│   │   │   └── session.py
│   │   ├── models
│   │   │   ├── user.py
│   │   │   └── workout.py
│   │   ├── schemas
│   │   │   ├── user.py
│   │   │   └── workout.py
│   │   ├── services
│   │   │   ├── ai_planner.py
│   │   │   ├── garmin.py
│   │   │   └── apple_health.py
│   │   └── main.py
│   ├── requirements.txt
│   └── pyproject.toml
└── frontend
    ├── app
    │   ├── index.tsx
    │   ├── dashboard.tsx
    │   ├── create-plan.tsx
    │   ├── create-workout.tsx
    │   ├── integrations.tsx
    │   └── plan
    │       └── [id].tsx
    ├── app.json
    ├── package.json
    └── tsconfig.json
```

## Setup

### Backend
1. Create a virtual environment and install dependencies:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Create a `.env` file in `backend` (optional but recommended):
   ```env
   DATABASE_URL=sqlite:///./app.db
   JWT_SECRET=change_me
   OPENAI_API_KEY=

   GARMIN_CLIENT_ID=
   GARMIN_CLIENT_SECRET=
   GARMIN_REDIRECT_URI=http://localhost:8000/integrations/garmin/callback
   GARMIN_AUTHORIZE_URL=
   GARMIN_TOKEN_URL=
   GARMIN_WEBHOOK_SECRET=change_me

   ADMIN_API_KEY=change_me_admin
   ```
3. Run the API:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend (Expo)
1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
2. Run on your platform:
   ```bash
   npm run ios
   # or
   npm run android
   # or
   npm run web
   ```

## API Highlights
- `POST /auth/register`, `POST /auth/login`
- `GET /profiles/me`, `PUT /profiles/me`
- `POST /workouts/plans`, `GET /workouts/plans`, `GET /workouts/plans/{id}`
- `POST /workouts`, `PATCH /workouts/{id}/complete`, `GET /workouts/today`
- `GET /integrations/garmin/connect`, `POST /integrations/garmin/webhook`
- `POST /integrations/apple-health/sync`, `GET /integrations/diagnostics`

## Notes
- Garmin and Apple Health require external setup and real credentials.
- AI plan generation uses OpenAI; a deterministic fallback is used when no API key is provided.

## License
MIT