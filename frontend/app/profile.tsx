import { useEffect, useState } from "react";
import { View, Text, TextInput, Button, Alert } from "react-native";

import { api } from "../src/api";
import { loadToken } from "../src/auth";

export default function ProfileScreen() {
  const [heightCm, setHeightCm] = useState("");
  const [weightKg, setWeightKg] = useState("");
  const [age, setAge] = useState("");
  const [trainingDays, setTrainingDays] = useState("");
  const [longTrainingDays, setLongTrainingDays] = useState("");
  const [latestRaceModality, setLatestRaceModality] = useState("");
  const [latestRacePerformance, setLatestRacePerformance] = useState("");

  async function loadProfile() {
    await loadToken();
    const rsp = await api.get("/profiles/me");
    const data = rsp.data;
    setHeightCm(String(data.height_cm ?? ""));
    setWeightKg(String(data.weight_kg ?? ""));
    setAge(String(data.age ?? ""));
    setTrainingDays((data.training_days || []).join(","));
    setLongTrainingDays((data.long_training_days || []).join(","));
    setLatestRaceModality(String(data.latest_race_modality ?? ""));
    setLatestRacePerformance(String(data.latest_race_performance ?? ""));
  }

  async function saveProfile() {
    try {
      await loadToken();
      await api.put("/profiles/me", {
        height_cm: Number(heightCm),
        weight_kg: Number(weightKg),
        age: Number(age),
        training_days: trainingDays.split(",").map((d) => d.trim()).filter(Boolean),
        long_training_days: longTrainingDays.split(",").map((d) => d.trim()).filter(Boolean),
        latest_race_modality: latestRaceModality.trim(),
        latest_race_performance: latestRacePerformance.trim(),
      });
      Alert.alert("Profile", "Saved");
    } catch (error: any) {
      Alert.alert("Error", error?.response?.data?.detail || "Could not save profile");
    }
  }

  useEffect(() => {
    loadProfile();
  }, []);

  return (
    <View style={{ flex: 1, padding: 16, gap: 10 }}>
      <Text style={{ fontSize: 22, fontWeight: "700" }}>Profile</Text>

      <TextInput placeholder="Height (cm)" value={heightCm} onChangeText={setHeightCm} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Weight (kg)" value={weightKg} onChangeText={setWeightKg} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Age" value={age} onChangeText={setAge} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Training days (Mon,Wed,Fri)" value={trainingDays} onChangeText={setTrainingDays} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Long training days (Sun)" value={longTrainingDays} onChangeText={setLongTrainingDays} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Latest race modality" value={latestRaceModality} onChangeText={setLatestRaceModality} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Latest race performance" value={latestRacePerformance} onChangeText={setLatestRacePerformance} style={{ borderWidth: 1, padding: 10 }} />

      <Button title="Save" onPress={saveProfile} />
    </View>
  );
}
