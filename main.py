from router import route_task
from memory import get_memory
print(" Cognitive Task Orchestrator Online")

task = input("Enter your task: ")

result = route_task(task)

print("\nSystem Output:")
print(result)

print("\n MEMORY LOG:")
for item in get_memory():
    print(item)
