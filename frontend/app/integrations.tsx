import { useEffect, useState } from "react";
import { View, Text, Button, TextInput, Alert } from "react-native";
import * as Linking from "expo-linking";
import { api } from "../src/api";
import { loadToken } from "../src/auth";

export default function IntegrationsScreen() {
  const [diag, setDiag] = useState<any>(null);
  const [externalUserId, setExternalUserId] = useState("");

  async function load() {
    await loadToken();
    const { data } = await api.get("/integrations/diagnostics");
    setDiag(data);
    setExternalUserId(data?.garmin?.external_user_id || "");
  }

  async function connectGarmin() {
    try {
      const { data } = await api.get("/integrations/garmin/connect");
      await Linking.openURL(data.authorize_url);
    } catch {
      Alert.alert("Error", "Could not start Garmin OAuth");
    }
  }

  async function saveMap() {
    try {
      await api.post("/integrations/garmin/map-user", { external_user_id: externalUserId });
      await load();
      Alert.alert("Saved", "Garmin user mapped");
    } catch {
      Alert.alert("Error", "Could not save mapping");
    }
  }

  useEffect(() => {
    load();
  }, []);

  return (
    <View style={{ flex: 1, padding: 16, gap: 10 }}>
      <Text style={{ fontSize: 22, fontWeight: "700" }}>Integrations</Text>

      <View style={{ borderWidth: 1, padding: 12, gap: 6 }}>
        <Text style={{ fontWeight: "700" }}>Garmin</Text>
        <Text>Connected: {diag?.garmin?.connected ? "Yes" : "No"}</Text>
        <Text>Last sync: {diag?.garmin?.last_sync_at || "-"}</Text>
        <Text>Refresh error: {diag?.garmin?.last_refresh_error || "-"}</Text>
        <TextInput
          placeholder="Garmin external user id"
          value={externalUserId}
          onChangeText={setExternalUserId}
          style={{ borderWidth: 1, padding: 10 }}
        />
        <Button title="Save Garmin User Mapping" onPress={saveMap} />
        <Button title="Connect Garmin" onPress={connectGarmin} />
      </View>

      <View style={{ borderWidth: 1, padding: 12, gap: 6 }}>
        <Text style={{ fontWeight: "700" }}>Apple Health</Text>
        <Text>Last sync: {diag?.apple_health?.last_sync_at || "-"}</Text>
      </View>

      <Button title="Refresh" onPress={load} />
    </View>
  );
}