# Personal Trainer App

## Overview
The Personal Trainer App is a comprehensive fitness application designed to help users achieve their fitness goals through personalized workout plans, user profiles, and integration with popular health tracking services like Garmin and Apple Health. The app features a Python backend and a Node.js frontend, making it accessible on Android, Apple, and web platforms.

## Features
- **AI-Generated Workout Plans**: Utilize AI to create customized workout plans based on user preferences and performance data.
- **User Profiles**: Users can create and manage their profiles, including personal information and fitness goals.
- **Integration with Garmin and Apple Health**: Sync workout data from Garmin and Apple Health to track performance and progress.
- **Multi-Platform Support**: Available on Android, iOS, and web platforms.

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
├── frontend
│   ├── src
│   │   ├── components
│   │   │   └── index.ts
│   │   ├── navigation
│   │   │   └── index.tsx
│   │   ├── screens
│   │   │   ├── HomeScreen.tsx
│   │   │   ├── ProfileScreen.tsx
│   │   │   └── WorkoutPlanScreen.tsx
│   │   ├── services
│   │   │   ├── api.ts
│   │   │   └── health.ts
│   │   ├── types
│   │   │   └── index.ts
│   │   └── App.tsx
│   ├── app.json
│   ├── package.json
│   └── tsconfig.json
├── package.json
└── README.md
```

## Setup Instructions

### Backend
1. Navigate to the `backend` directory.
2. Install the required Python packages:
   ```
   pip install -r requirements.txt
   ```
3. Run the backend server:
   ```
   uvicorn app.main:app --reload
   ```

### Frontend
1. Navigate to the `frontend` directory.
2. Install the required Node.js packages:
   ```
   npm install
   ```
3. Start the frontend application:
   ```
   npm start
   ```

## Usage
- Users can register and log in to access personalized workout plans.
- Users can view and update their profiles.
- Users can sync their workout data from Garmin and Apple Health for better tracking.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License.