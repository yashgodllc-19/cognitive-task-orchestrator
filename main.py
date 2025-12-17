from router import route_task

print("🧠 Cognitive Task Orchestrator Online")

task = input("Enter your task: ")

result = route_task(task)

print("\nSystem Output:")
print(result)
