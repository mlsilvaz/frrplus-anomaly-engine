import { API_BASE } from "./config";

async function postJson(path, payload) {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  return response.json();
}

export function requestSinglePrediction(features) {
  return postJson("/predict", { features });
}

export function requestBatchPrediction(items) {
  return postJson("/predict-batch", { items });
}
