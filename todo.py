import json
import os

TASK_FILE = "tasks.json"

class ToDo:
    def __init__(self):
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(TASK_FILE):
            with open(TASK_FILE, "r") as f:
                return json.load(f)
        return []

    def save_tasks(self):
        with open(TASK_FILE, "w") as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, title):
        task = {"title": title, "completed": False}
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task '{title}' added!")

    def view_tasks(self):
        if not self.tasks:
            print("⚠ No tasks found!")
            return
        for i, t in enumerate(self.tasks, start=1):
            status = "✔" if t["completed"] else "❌"
            print(f"{i}. [{status}] {t['title']}")

    def complete_task(self, index):
        try:
            self.tasks[index]["completed"] = True
            self.save_tasks()
            print(f"✅ Task '{self.tasks[index]['title']}' marked complete!")
        except IndexError:
            print("⚠ Invalid task number!")

    def delete_task(self, index):
        try:
            task = self.tasks.pop(index)
            self.save_tasks()
            print(f"🗑 Task '{task['title']}' deleted!")
        except IndexError:
            print("⚠ Invalid task number!")

    def search_tasks(self, keyword):
        found = [t for t in self.tasks if keyword.lower() in t["title"].lower()]
        if found:
            for i, t in enumerate(found, start=1):
                status = "✔" if t["completed"] else "❌"
                print(f"{i}. [{status}] {t['title']}")
        else:
            print("⚠ No tasks matched your search.")