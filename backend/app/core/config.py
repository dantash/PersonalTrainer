import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_default_secret_key'
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///site.db'
    GARMIN_API_KEY = os.environ.get('GARMIN_API_KEY') or 'your_garmin_api_key'
    APPLE_HEALTH_API_KEY = os.environ.get('APPLE_HEALTH_API_KEY') or 'your_apple_health_api_key'
    AI_PLANNER_API_KEY = os.environ.get('AI_PLANNER_API_KEY') or 'your_ai_planner_api_key'
    DEBUG = os.environ.get('DEBUG', 'False') == 'True'