import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { evaluatePrompt } from "../api/client";
import PolicyBanner from "../components/PolicyBanner";
import ScoreCard from "../components/ScoreCard";
import MissingSlots from "../components/MissingSlots";

export default function Evaluate() {
  const [prompt, setPrompt] = useState("");
  const m = useMutation({ mutationFn: () => evaluatePrompt(prompt) });

  return (
    <section>
      <h2>Evaluate a prompt</h2>
      <textarea value={prompt} onChange={(e) => setPrompt(e.target.value)}
                placeholder="Paste a prompt..." />
      <button disabled={!prompt.trim() || m.isPending} onClick={() => m.mutate()}>
        {m.isPending ? "Evaluating..." : "Evaluate"}
      </button>
      {m.error && <p style={{ color: "crimson" }}>{String(m.error)}</p>}
      {m.data && (
        <>
          <PolicyBanner policy={m.data.policy} />
          {m.data.intent && (
            <p>Task: <strong>{m.data.intent.task}</strong>{" "}
              <small>({m.data.intent.evaluator}, {m.data.intent.confidence})</small></p>
          )}
          <MissingSlots items={m.data.missing_requirements} />
          {m.data.prompt_quality && <ScoreCard pq={m.data.prompt_quality} />}
        </>
      )}
    </section>
  );
}
