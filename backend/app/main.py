from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, profiles, workouts, integrations

app = FastAPI()

# CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update this to restrict origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(profiles.router, prefix="/profiles", tags=["profiles"])
app.include_router(workouts.router, prefix="/workouts", tags=["workouts"])
app.include_router(integrations.router, prefix="/integrations", tags=["integrations"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Personal Trainer App API!"}