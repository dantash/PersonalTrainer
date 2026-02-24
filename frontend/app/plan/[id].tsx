import { useEffect, useState } from "react";
import { View, Text, Button } from "react-native";
import { useLocalSearchParams } from "expo-router";

import { api } from "../../src/api";

export default function PlanDetailsScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const [plan, setPlan] = useState<any>(null);

  async function load() {
    if (!id) return;
    const rsp = await api.get(`/workouts/plans/${id}`);
    setPlan(rsp.data);
  }

  async function completeWorkout(workoutId: number) {
    await api.patch(`/workouts/${workoutId}/complete`, {});
    await load();
  }

  useEffect(() => {
    load();
  }, [id]);

  if (!plan) {
    return <View style={{ flex: 1, padding: 16 }}><Text>Loading plan...</Text></View>;
  }

  return (
    <View style={{ flex: 1, padding: 16, gap: 10 }}>
      <Text style={{ fontSize: 22, fontWeight: "700" }}>{plan.title}</Text>
      <Text>{plan.modality} • {plan.status}</Text>

      {plan.workouts.map((workout: any) => (
        <View key={workout.id} style={{ borderWidth: 1, padding: 10, gap: 6 }}>
          <Text>{workout.date} — {workout.title}</Text>
          <Text>{workout.completed ? "Executed" : "Planned"}</Text>
          <Text>{workout.details}</Text>
          {!workout.completed && (
            <Button title="Mark Complete" onPress={() => completeWorkout(workout.id)} />
          )}
        </View>
      ))}
    </View>
  );
}
