"use client";

//display a single task
//pass in task & on toogle, updates completed based on toggle (the checkbox)
export default function TaskItem({ task, onToggle }) {
    return (
        <li className="flex items-start gap-3 border-b py-3">
            <input 
                type="checkbox"
                checked={task.completed}
                onChange={() => onToggle(task)}
                className="mt-1 h-4 w-4"
            />
            
            <div className="flex-1">
                <p className={task.completed ? "text-gray-400 line-through" : ""}>
                    {task.title}
                </p>
                {task.description && (
                    <p className="text-sm text-gray-600">{task.description}</p>
                )}
            </div>
        </li>
    )
}