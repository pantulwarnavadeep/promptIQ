import type { FastEvaluation } from "../types/evaluation";

export async function evaluatePrompt(prompt: string, response?: string): Promise<FastEvaluation> {
  const r = await fetch("/api/v1/evaluate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt, response: response || null }),
  });
  if (!r.ok) throw new Error(`API ${r.status}`);
  return r.json();
}
