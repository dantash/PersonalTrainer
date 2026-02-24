import { useEffect, useState } from "react";
import { View, Text, Button, Pressable } from "react-native";
import { router } from "expo-router";

import { api } from "../src/api";
import { loadToken, clearToken } from "../src/auth";

export default function DashboardScreen() {
  const [today, setToday] = useState<any[]>([]);
  const [plans, setPlans] = useState<any[]>([]);
  const [status, setStatus] = useState<string>("active");

  async function load() {
    await loadToken();
    const [todayRsp, plansRsp] = await Promise.all([
      api.get("/workouts/today"),
      api.get("/workouts/plans", { params: { status } }),
    ]);
    setToday(todayRsp.data);
    setPlans(plansRsp.data);
  }

  async function logout() {
    await clearToken();
    router.replace("/");
  }

  useEffect(() => {
    load();
  }, [status]);

  return (
    <View style={{ flex: 1, padding: 16, gap: 12 }}>
      <Text style={{ fontSize: 22, fontWeight: "700" }}>Dashboard</Text>

      <Button title="Profile" onPress={() => router.push("/profile")} />
      <Button title="Create Workout" onPress={() => router.push("/create-workout")} />
      <Button title="Create Plan" onPress={() => router.push("/create-plan")} />
      <Button title="Integrations" onPress={() => router.push("/integrations")} />
      <Button title="Logout" onPress={logout} />

      <Text style={{ fontSize: 18, fontWeight: "700" }}>Today's Workouts</Text>
      {today.map((workout) => (
        <Pressable key={workout.id} onPress={() => router.push(`/plan/${workout.plan_id}`)} style={{ borderWidth: 1, padding: 10 }}>
          <Text>{workout.title}</Text>
          <Text>{workout.completed ? "✅ completed" : "⏳ pending"}</Text>
        </Pressable>
      ))}

      <View style={{ flexDirection: "row", gap: 8 }}>
        <Button title="Active" onPress={() => setStatus("active")} />
        <Button title="Stopped" onPress={() => setStatus("stopped")} />
        <Button title="Completed" onPress={() => setStatus("completed")} />
      </View>

      <Text style={{ fontSize: 18, fontWeight: "700" }}>Plans</Text>
      {plans.map((plan) => (
        <Pressable key={plan.id} onPress={() => router.push(`/plan/${plan.id}`)} style={{ borderWidth: 1, padding: 10 }}>
          <Text>{plan.title}</Text>
          <Text>{plan.modality} • {plan.status}</Text>
        </Pressable>
      ))}
    </View>
  );
}