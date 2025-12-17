from tools import reasoning_tool, planning_tool, writing_tool, analysis_tool

def route_task(task):
    task = task.lower()

    if "why" in task or "how" in task:
        return reasoning_tool(task)

    if "plan" in task:
        return planning_tool(task)

    if "write" in task:
        return writing_tool(task)

    return analysis_tool(task)
