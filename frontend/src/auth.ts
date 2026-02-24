import AsyncStorage from "@react-native-async-storage/async-storage";

import { setAuthToken } from "./api";

const TOKEN_KEY = "pt_token";

export async function saveToken(token: string) {
  await AsyncStorage.setItem(TOKEN_KEY, token);
  setAuthToken(token);
}

export async function loadToken() {
  const token = await AsyncStorage.getItem(TOKEN_KEY);
  setAuthToken(token);
  return token;
}

export async function clearToken() {
  await AsyncStorage.removeItem(TOKEN_KEY);
  setAuthToken(null);
}
