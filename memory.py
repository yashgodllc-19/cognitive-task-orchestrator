memory_log = []

def save_to_memory(task, mode):
    memory_log.append({
        "task": task,
        "mode": mode
    })

def get_memory():
    return memory_log
