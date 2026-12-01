"use client";

import { useEffect, useState } from "react";
import { getTasks } from "../lib/api";


export default function Home() {

  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    getTasks()
      //on success, call the function
      .then(data => setTasks(data))
      //on failure, make error appear
      .catch((err) => setError(err.message))
      // either way, always turn off 'Loading' message
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="mx-auto max-w-2xl p-6">
      <h1 className="mb-6 text-3xl font-bold">Task Manager</h1>

      { error && ( <p classNme="mb-4 rounded bg-red-100 p-3 text-red-700">Error: {error}</p>)}

      <ul> 
        {tasks.map((task) => (
          // use id for key as must be unique
          <li key={task.id} className="border-b py-2">
            {task.title}
          </li>
        ))}
      </ul>
    </main>
  );
}