// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { api } from "./base";
import type {
  PythonExecuteResponse,
} from "../types";

export async function executePython(payload: { code: string; timeout_seconds?: number }): Promise<PythonExecuteResponse> {
  const { data } = await api.post<PythonExecuteResponse>("/v1/scripting/python/execute", payload);
  return data;
}
