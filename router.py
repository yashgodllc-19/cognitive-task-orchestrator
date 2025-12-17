from tools import reasoning_tool, planning_tool, writing_tool, analysis_tool
from memory import save_to_memory

def route_task(task):
    task_lower = task.lower()

    if "why" in task_lower or "how" in task_lower:
        save_to_memory(task, "REASONING")
        return reasoning_tool(task)

    if "plan" in task_lower:
        save_to_memory(task, "PLANNING")
        return planning_tool(task)

    if "write" in task_lower:
        save_to_memory(task, "WRITING")
        return writing_tool(task)

    save_to_memory(task, "ANALYSIS")
    return analysis_tool(task)
