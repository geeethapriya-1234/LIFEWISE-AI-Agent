
from app.tool_executor import execute_tool
from app.intent_parser import parse_request
from app.memory import AgentMemory
from app.logger import log_activity, log_error
from tools.task_tool import add_task, list_tasks, complete_task, prioritize_tasks

memory = AgentMemory()

print("===== ORCHESTRATE STUDENT AGENT =====")
print("Commands:")
print("add task | title | YYYY-MM-DD")
print("list tasks")
print("complete task | ID")
print("prioritize tasks")
print("history | clear | exit")

log_activity("Student Agent started.")

while True:
    message = input("\nYou: ").strip()
    command = message.lower()

    if command == "exit":
        print("Agent: Goodbye!")
        log_activity("Agent stopped.")
        break

    if command == "history":
        print(memory.show_history())
        continue

    if command == "clear":
        memory.clear_memory()
        print("Agent: Memory cleared!")
        continue

    if command.startswith("add task |"):
        try:
            _, title, deadline = message.split("|", 2)
            result = add_task(title.strip(), deadline.strip())
            response = f"Task added: {result}"
        except ValueError:
            response = "Use: add task | title | YYYY-MM-DD"

    elif command == "list tasks":
        response = str(list_tasks())

    elif command == "prioritize tasks":
        tasks = prioritize_tasks()
        if not tasks:
            response = "No tasks available."
        else:
            response = "\n".join(
                f"{task['title']} | {task['deadline']} | {task['priority']}"
                for task in tasks
            )

    elif command.startswith("complete task |"):
        try:
            task_id = int(message.split("|", 1)[1].strip())
            response = str(complete_task(task_id))
        except ValueError:
            response = "Please enter a valid task ID."

    elif command in ["hello", "hi", "hey"]:
        response = "Hello! I'm your Student Productivity Agent. How can I help?"

    else:
        request = parse_request(message)

        if request:
            tool_name, a, b = request
            result = execute_tool(tool_name, a, b)
            response = str(result.get("result", result.get("message")))
        else:
            response = "I couldn't understand that request."

    print("Agent:", response)
    memory.add_message(message, response)
    log_activity(f"User request processed: {message}")
