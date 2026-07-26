import { useEffect, useState } from "react";

const API = import.meta.env.DEV ? "/api" : "http://localhost:8000";
const USER = "demo-user";

export default function App() {
  const [problems, setProblems] = useState([]);
  const [active, setActive] = useState(null);
  const [detail, setDetail] = useState(null);
  const [hint, setHint] = useState(null);
  const [hintLevel, setHintLevel] = useState(0);
  const [progress, setProgress] = useState(null);

  useEffect(() => {
    fetch(`${API}/problems`)
      .then((r) => r.json())
      .then((d) => {
        setProblems(d.problems);
        if (d.problems[0]) setActive(d.problems[0].id);
      });
    refreshProgress();
  }, []);

  useEffect(() => {
    if (!active) return;
    setHint(null);
    setHintLevel(0);
    fetch(`${API}/problems/${active}`)
      .then((r) => r.json())
      .then(setDetail);
  }, [active]);

  async function refreshProgress() {
    const r = await fetch(`${API}/progress/${USER}`);
    setProgress(await r.json());
  }

  async function askHint() {
    const r = await fetch(`${API}/hints/${active}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: USER, level: hintLevel }),
    });
    const data = await r.json();
    setHint(data);
    if (!data.exhausted) setHintLevel(data.level + 1);
    refreshProgress();
  }

  async function markSolved() {
    await fetch(`${API}/progress/solve`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: USER, problem_id: active }),
    });
    refreshProgress();
  }

  const solved = new Set(progress?.solved ?? []);

  return (
    <div style={{ fontFamily: "system-ui", maxWidth: 900, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>code-tutor</h1>
      <p>LeetCode-style drills with Socratic hints — no answer keys, just nudges.</p>
      {progress && (
        <p style={{ color: "#555" }}>
          Solved {progress.solved_count} / {problems.length}
        </p>
      )}

      <div style={{ display: "flex", gap: "1.5rem", marginTop: "1rem" }}>
        <ul style={{ listStyle: "none", padding: 0, minWidth: 200 }}>
          {problems.map((p) => (
            <li key={p.id} style={{ marginBottom: 6 }}>
              <button
                type="button"
                onClick={() => setActive(p.id)}
                style={{ fontWeight: active === p.id ? 700 : 400 }}
              >
                {solved.has(p.id) ? "✓ " : ""}
                [{p.difficulty}] {p.title}
              </button>
            </li>
          ))}
        </ul>

        {detail && (
          <div style={{ flex: 1 }}>
            <h2>{detail.title}</h2>
            <p>{detail.description}</p>
            <pre style={{ background: "#f4f4f4", padding: 12 }}>{detail.starter_code}</pre>
            <div style={{ display: "flex", gap: 8, marginTop: 12 }}>
              <button type="button" onClick={askHint}>
                {hint ? "Next hint" : "Get a hint"}
              </button>
              <button type="button" onClick={markSolved}>
                Mark solved
              </button>
            </div>
            {hint && (
              <blockquote style={{ borderLeft: "4px solid #4a90d9", paddingLeft: 12, marginTop: 12 }}>
                {hint.hint}
              </blockquote>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
