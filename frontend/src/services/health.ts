import { fetchGarminData, fetchAppleHealthData } from './api';

export const getHealthData = async (userId) => {
    try {
        const garminData = await fetchGarminData(userId);
        const appleHealthData = await fetchAppleHealthData(userId);
        
        return {
            garmin: garminData,
            appleHealth: appleHealthData,
        };
    } catch (error) {
        console.error('Error fetching health data:', error);
        throw error;
    }
};