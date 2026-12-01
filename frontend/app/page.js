"use client";

import { useEffect, useState } from "react";
import { createTask, getTasks, setCompleted } from "../lib/api";
import TaskItem from "@/components/TaskItem";

export default function Home() {

  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  useEffect(() => {
    getTasks()
      //on success, call the function
      .then(data => setTasks(data))
      //on failure, make error appear
      .catch((err) => setError(err.message))
      // either way, always turn off 'Loading' message
      .finally(() => setLoading(false));
  }, []);

  //handle create task
  async function handleAdd(e) {
    //stop page reload on submission
    e.preventDefault();
    //if title is empty, doesn't work
    if (!title.trim()) return;
    try {
      //wait for api to respond & store the new task 
      const newTask = await createTask(title.trim(), description.trim());
      //add new task to the existing list of tasks
      setTasks((prev) => [...prev, newTask]);
      setTitle("");
      setDescription("");
      setError("");
    } catch (err) {
      setError(err.message);
    }
  }
  //handle completed/not completed depending on status of the checkbox 'toggle'
  async function handleToggle(task) {
    try {
      // switches between completed = true | false
      const updated = await setCompleted(task.id, !task.completed);
      // takes exisitng list of tasks, and swaps out the task(id) with updated task (with updated completed status
      setTasks((prev) => prev.map((t) => (t.id === updated.id ? updated : t)));
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main className="mx-auto max-w-2xl p-6">
      <h1 className="mb-6 text-3xl font-bold">Task Manager</h1>

      <form onSubmit={handleAdd} className="mb-6 space-y-2">
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Task title"
          className="w-full rounded border p-2"
        />
        <textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Description (optional)"
          rows={2}
          className="w-full rounded border p-2"
        />
        <button
          type="submit"
          disabled={!title.trim()}
          className="rounded bg-blue-600 px-4 py-2 text-white hover:bg-blue-700 disabled:opacity-50"
        >
          Add task
        </button>
      </form>


      { error && ( <p classNAme="mb-4 rounded bg-red-100 p-3 text-red-700">Error: {error}</p>)}

      {loading && <p className="text-gray-500">Loading tasks..</p>}
      {!loading && !error && tasks.length === 0 && (<p className="text-gray-500">No tasks yet..</p>)}

      <ul> 
        {tasks.map((task) => (
          // use id for key as must be unique
          
          <TaskItem key={task.id} task={task} onToggle={handleToggle} />
        ))}
      </ul>
    </main>
  );
}