import React ,{ useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [message, setMessage] = useState("Connecting to FastAPI...");
  const [tasks, setTasks] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      try {
        const [homeResponse, tasksResponse] = await Promise.all([
          axios.get(`${API_URL}/`),
          axios.get(`${API_URL}/tasks`),
        ]);

        setMessage(homeResponse.data.message);
        setTasks(tasksResponse.data);
        setError("");
      } catch (err) {
        setError(
          "Could not connect to FastAPI. Make sure the backend is running at http://127.0.0.1:8000."
        );
        console.error(err);
      }
    }

    loadData();
  }, []);

  return (
    <main className="page">
      <section className="card">
        <p className="eyebrow">FARM STACK DEMO</p>
        <h1>React + FastAPI</h1>
        <p className="subtitle">Your frontend is calling your backend API.</p>

        {error ? (
          <div className="status error">{error}</div>
        ) : (
          <div className="status success">✓ {message}</div>
        )}

        <h2>My Tasks</h2>
        {tasks.length === 0 && !error ? (
          <p className="muted">Loading tasks...</p>
        ) : (
          <ul className="task-list">
            {tasks.map((task) => (
              <li key={task.id} className="task">
                <span>{task.title}</span>
                <span className={task.completed ? "completed" : "pending"}>
                  {task.completed ? "Completed" : "Pending"}
                </span>
              </li>
            ))}
          </ul>
        )}

        <p className="hint">
          API endpoints: <code>GET /</code> and <code>GET /tasks</code>
        </p>
      </section>
    </main>
  );
}

export default App;
