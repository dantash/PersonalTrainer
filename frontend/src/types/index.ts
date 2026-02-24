export interface UserProfile {
    id: string;
    name: string;
    age: number;
    height: number; // in cm
    weight: number; // in kg
    trainingPreferences: string[];
}

export interface Workout {
    id: string;
    type: string;
    duration: number; // in minutes
    performanceMetrics: {
        caloriesBurned: number;
        heartRate: number; // average heart rate during the workout
    };
}

export interface WorkoutPlan {
    id: string;
    userId: string;
    workouts: Workout[];
    createdAt: Date;
    updatedAt: Date;
}

export interface HealthData {
    steps: number;
    activeCalories: number;
    workouts: Workout[];
}