import { useEffect, useState } from "react";
import { View, Text, TextInput, Button, Alert } from "react-native";
import { router } from "expo-router";

import { api } from "../src/api";
import { loadToken, saveToken } from "../src/auth";

export default function LandingScreen() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  useEffect(() => {
    (async () => {
      const token = await loadToken();
      if (token) router.replace("/dashboard");
    })();
  }, []);

  async function auth(register: boolean) {
    try {
      const endpoint = register ? "/auth/register" : "/auth/login";
      const rsp = await api.post(endpoint, { email, password });
      if (rsp.data?.access_token) {
        await saveToken(rsp.data.access_token);
        router.replace("/dashboard");
      } else {
        Alert.alert("Auth", "No token returned.");
      }
    } catch (error: any) {
      Alert.alert("Auth failed", error?.response?.data?.detail || "Please try again.");
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, justifyContent: "center", gap: 10 }}>
      <Text style={{ fontSize: 28, fontWeight: "700" }}>Personal Trainer AI</Text>
      <Text>Create adaptive plans (2-40 weeks) for running, triathlon, duathlon, cycling, and lifting.</Text>

      <TextInput
        placeholder="Email"
        value={email}
        onChangeText={setEmail}
        autoCapitalize="none"
        style={{ borderWidth: 1, padding: 10 }}
      />
      <TextInput
        placeholder="Password"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
        style={{ borderWidth: 1, padding: 10 }}
      />

      <Button title="Login" onPress={() => auth(false)} />
      <Button title="Register" onPress={() => auth(true)} />
    </View>
  );
}
