new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

done_task_name = "task_005"
completed_tasks.append(new_tasks.pop())

removed_task_name = "task_007"
new_tasks.remove(removed_task_name)

print(new_tasks[len(new_tasks) - 1])