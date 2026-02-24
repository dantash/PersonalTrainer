import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api'; // Update with your backend URL

// User Authentication
export const login = async (credentials) => {
    const response = await axios.post(`${API_BASE_URL}/auth/login`, credentials);
    return response.data;
};

export const register = async (userData) => {
    const response = await axios.post(`${API_BASE_URL}/auth/register`, userData);
    return response.data;
};

// User Profiles
export const getUserProfile = async (userId) => {
    const response = await axios.get(`${API_BASE_URL}/profiles/${userId}`);
    return response.data;
};

export const updateUserProfile = async (userId, profileData) => {
    const response = await axios.put(`${API_BASE_URL}/profiles/${userId}`, profileData);
    return response.data;
};

// Workouts
export const getWorkoutPlans = async () => {
    const response = await axios.get(`${API_BASE_URL}/workouts`);
    return response.data;
};

export const createWorkoutPlan = async (workoutData) => {
    const response = await axios.post(`${API_BASE_URL}/workouts`, workoutData);
    return response.data;
};

export const updateWorkoutPlan = async (workoutId, workoutData) => {
    const response = await axios.put(`${API_BASE_URL}/workouts/${workoutId}`, workoutData);
    return response.data;
};