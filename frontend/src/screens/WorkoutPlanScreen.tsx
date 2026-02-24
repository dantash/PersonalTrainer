import React, { useEffect, useState } from 'react';
import { View, Text, Button, FlatList, StyleSheet } from 'react-native';
import { fetchWorkoutPlans } from '../services/api';

const WorkoutPlanScreen = () => {
    const [workoutPlans, setWorkoutPlans] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadWorkoutPlans = async () => {
            try {
                const plans = await fetchWorkoutPlans();
                setWorkoutPlans(plans);
            } catch (error) {
                console.error('Error fetching workout plans:', error);
            } finally {
                setLoading(false);
            }
        };

        loadWorkoutPlans();
    }, []);

    const renderWorkoutPlan = ({ item }) => (
        <View style={styles.planContainer}>
            <Text style={styles.planTitle}>{item.title}</Text>
            <Text>{item.description}</Text>
            <Button title="View Details" onPress={() => {/* Navigate to details */}} />
        </View>
    );

    if (loading) {
        return <Text>Loading...</Text>;
    }

    return (
        <FlatList
            data={workoutPlans}
            renderItem={renderWorkoutPlan}
            keyExtractor={(item) => item.id.toString()}
        />
    );
};

const styles = StyleSheet.create({
    planContainer: {
        padding: 16,
        borderBottomWidth: 1,
        borderBottomColor: '#ccc',
    },
    planTitle: {
        fontSize: 18,
        fontWeight: 'bold',
    },
});

export default WorkoutPlanScreen;