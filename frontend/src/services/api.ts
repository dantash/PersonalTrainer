import { api } from "../api";

export const login = async (credentials: { email: string; password: string }) => {
    const response = await api.post("/auth/login", credentials);
    return response.data;
};

export const register = async (userData: { email: string; password: string }) => {
    const response = await api.post("/auth/register", userData);
    return response.data;
};

export const getUserProfile = async () => {
    const response = await api.get("/profiles/me");
    return response.data;
};

export const updateUserProfile = async (profileData: any) => {
    const response = await api.put("/profiles/me", profileData);
    return response.data;
};

export const getWorkoutPlans = async () => {
    const response = await api.get("/workouts/plans");
    return response.data;
};

export const createWorkoutPlan = async (workoutData: any) => {
    const response = await api.post("/workouts/plans", workoutData);
    return response.data;
};

export const updateWorkoutPlan = async (workoutId: number) => {
    const response = await api.patch(`/workouts/${workoutId}/complete`, {});
    return response.data;
};