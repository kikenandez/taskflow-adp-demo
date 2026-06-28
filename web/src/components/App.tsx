import { useEffect, useState } from "react";
import { Task, listTasks, createTask } from "../api";

export function App() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");

  useEffect(() => {
    listTasks().then(setTasks);
  }, []);

  async function add() {
    if (!title.trim()) return;
    const t = await createTask(title.trim());
    setTasks((prev) => [...prev, t]);
    setTitle("");
  }

  return (
    <main style={{ fontFamily: "system-ui", maxWidth: 480, margin: "2rem auto" }}>
      <h1>TaskFlow</h1>
      <div style={{ display: "flex", gap: 8 }}>
        <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="New task" />
        <button onClick={add}>Add</button>
      </div>
      <ul>
        {tasks.map((t) => (
          <li key={t.id}>{t.title}</li>
        ))}
      </ul>
    </main>
  );
}
