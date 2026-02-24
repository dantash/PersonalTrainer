import React from 'react';
import { View, Text, Button } from 'react-native';
import { useNavigation } from '@react-navigation/native';

const HomeScreen = () => {
    const navigation = useNavigation();

    const handleWorkoutPlanPress = () => {
        navigation.navigate('WorkoutPlan');
    };

    const handleProfilePress = () => {
        navigation.navigate('Profile');
    };

    return (
        <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
            <Text style={{ fontSize: 24, marginBottom: 20 }}>Welcome to Your Personal Trainer App!</Text>
            <Button title="View Workout Plans" onPress={handleWorkoutPlanPress} />
            <Button title="Go to Profile" onPress={handleProfilePress} />
        </View>
    );
};

export default HomeScreen;