import { useState } from "react";
import { View, TextInput, Button, Alert } from "react-native";
import { router } from "expo-router";
import { api } from "../src/api";
import { loadToken } from "../src/auth";

export default function CreateWorkoutScreen() {
  const [planId, setPlanId] = useState("");
  const [date, setDate] = useState(""); // YYYY-MM-DD
  const [title, setTitle] = useState("");
  const [details, setDetails] = useState("");
  const [distance, setDistance] = useState("0");

  async function onSave() {
    try {
      await loadToken();
      await api.post("/workouts", {
        plan_id: Number(planId),
        date,
        title,
        details,
        planned_distance_km: Number(distance || "0"),
      });
      Alert.alert("Success", "Workout created");
      router.back();
    } catch (e: any) {
      Alert.alert("Error", e?.response?.data?.detail || "Failed to create workout");
    }
  }

  return (
    <View style={{ flex: 1, padding: 16, gap: 10 }}>
      <TextInput placeholder="Plan ID" value={planId} onChangeText={setPlanId} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Date (YYYY-MM-DD)" value={date} onChangeText={setDate} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Title" value={title} onChangeText={setTitle} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Details" value={details} onChangeText={setDetails} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Distance (km)" value={distance} onChangeText={setDistance} style={{ borderWidth: 1, padding: 10 }} />
      <Button title="Create Workout" onPress={onSave} />
    </View>
  );
}