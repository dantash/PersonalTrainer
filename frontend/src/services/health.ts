import { api } from "../api";

export const getHealthData = async () => {
  const response = await api.get("/integrations/diagnostics");
  return response.data;
};