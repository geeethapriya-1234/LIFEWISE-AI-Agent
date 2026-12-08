
import json
from pathlib import Path


class AgentMemory:
    def __init__(self):
        self.file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "conversation_history.json"
        )

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if self.file_path.exists():
            with open(self.file_path, "r", encoding="utf-8") as file:
                self.history = json.load(file)
        else:
            self.history = []

    def add_message(self, user, agent):
        self.history.append({
            "user": user,
            "agent": agent
        })
        self.save_memory()

    def show_history(self):
        return self.history

    def clear_memory(self):
        self.history = []
        self.save_memory()

    def save_memory(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)


if __name__ == "__main__":
    memory = AgentMemory()

    memory.add_message(
        "What is 10 plus 20?",
        "30"
    )

    print("Memory saved successfully!")
    print("Saved at:", memory.file_path)
