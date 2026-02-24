import React, { useEffect, useState } from 'react';
import { View, Text, TextInput, Button, StyleSheet } from 'react-native';
import { getUserProfile, updateUserProfile } from '../services/api';

const ProfileScreen = () => {
    const [profile, setProfile] = useState({
        name: '',
        height: '',
        weight: '',
        age: '',
        trainingPreferences: '',
    });

    useEffect(() => {
        const fetchProfile = async () => {
            const userProfile = await getUserProfile();
            setProfile(userProfile);
        };
        fetchProfile();
    }, []);

    const handleInputChange = (name, value) => {
        setProfile({ ...profile, [name]: value });
    };

    const handleSubmit = async () => {
        await updateUserProfile(profile);
        alert('Profile updated successfully!');
    };

    return (
        <View style={styles.container}>
            <Text style={styles.title}>Profile</Text>
            <TextInput
                style={styles.input}
                placeholder="Name"
                value={profile.name}
                onChangeText={(value) => handleInputChange('name', value)}
            />
            <TextInput
                style={styles.input}
                placeholder="Height (cm)"
                value={profile.height}
                onChangeText={(value) => handleInputChange('height', value)}
                keyboardType="numeric"
            />
            <TextInput
                style={styles.input}
                placeholder="Weight (kg)"
                value={profile.weight}
                onChangeText={(value) => handleInputChange('weight', value)}
                keyboardType="numeric"
            />
            <TextInput
                style={styles.input}
                placeholder="Age"
                value={profile.age}
                onChangeText={(value) => handleInputChange('age', value)}
                keyboardType="numeric"
            />
            <TextInput
                style={styles.input}
                placeholder="Training Preferences"
                value={profile.trainingPreferences}
                onChangeText={(value) => handleInputChange('trainingPreferences', value)}
            />
            <Button title="Update Profile" onPress={handleSubmit} />
        </View>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        padding: 20,
        backgroundColor: '#fff',
    },
    title: {
        fontSize: 24,
        marginBottom: 20,
    },
    input: {
        height: 40,
        borderColor: 'gray',
        borderWidth: 1,
        marginBottom: 15,
        paddingHorizontal: 10,
    },
});

export default ProfileScreen;