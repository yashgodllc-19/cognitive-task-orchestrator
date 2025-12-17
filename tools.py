def reasoning_tool(task):
    return (
        " MODE: REASONING\n"
        f"Task received: {task}\n"
        "Action: Thinking step-by-step to understand the problem."
    )

def planning_tool(task):
    return (
        " MODE: PLANNING\n"
        f"Task received: {task}\n"
        "Action: Breaking the task into clear, ordered steps."
    )

def writing_tool(task):
    return (
        " MODE: WRITING\n"
        f"Task received: {task}\n"
        "Action: Structuring content clearly and logically."
    )

def analysis_tool(task):
    return (
        " MODE: ANALYSIS\n"
        f"Task received: {task}\n"
        "Action: Analyzing the task to identify key factors."
    )

