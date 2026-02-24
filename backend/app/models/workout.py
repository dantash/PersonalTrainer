class Workout:
    def __init__(self, workout_type: str, duration: int, performance_metrics: dict):
        self.workout_type = workout_type
        self.duration = duration  # duration in minutes
        self.performance_metrics = performance_metrics  # e.g., {'calories_burned': 300, 'heart_rate': 150}

    def __repr__(self):
        return f"<Workout(type={self.workout_type}, duration={self.duration}, metrics={self.performance_metrics})>"