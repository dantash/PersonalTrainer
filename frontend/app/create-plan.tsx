import { useState } from "react";
import { View, Text, TextInput, Button, Switch, Alert } from "react-native";
import { router } from "expo-router";

import { api } from "../src/api";
import { loadToken } from "../src/auth";

export default function CreatePlanScreen() {
  const [title, setTitle] = useState("");
  const [modality, setModality] = useState("running");
  const [weeks, setWeeks] = useState("8");
  const [includeCurrent, setIncludeCurrent] = useState(true);
  const [bestPerformance, setBestPerformance] = useState("");
  const [distanceKm, setDistanceKm] = useState("");

  async function createPlan() {
    try {
      await loadToken();
      const rsp = await api.post("/workouts/plans", {
        title,
        modality,
        weeks: Number(weeks),
        include_current_workouts: includeCurrent,
        best_recent_performance: bestPerformance,
        performance_distance_km: Number(distanceKm),
      });
      router.replace(`/plan/${rsp.data.id}`);
    } catch (error: any) {
      Alert.alert("Error", error?.response?.data?.detail || "Could not create plan");
    }
  }

  return (
    <View style={{ flex: 1, padding: 16, gap: 10 }}>
      <Text style={{ fontSize: 22, fontWeight: "700" }}>Create Plan</Text>

      <TextInput placeholder="Title" value={title} onChangeText={setTitle} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Modality (running/triathlon/duathlon/cycling/lifting)" value={modality} onChangeText={setModality} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Weeks (2-40)" value={weeks} onChangeText={setWeeks} style={{ borderWidth: 1, padding: 10 }} />
      <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
        <Text>Include current workouts</Text>
        <Switch value={includeCurrent} onValueChange={setIncludeCurrent} />
      </View>
      <TextInput placeholder="Best recent performance" value={bestPerformance} onChangeText={setBestPerformance} style={{ borderWidth: 1, padding: 10 }} />
      <TextInput placeholder="Performance distance (km)" value={distanceKm} onChangeText={setDistanceKm} style={{ borderWidth: 1, padding: 10 }} />

      <Button title="Create" onPress={createPlan} />
    </View>
  );
}
