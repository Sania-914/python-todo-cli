from todo import ToDo

def menu():
    todo = ToDo()
    while True:
        print("\n📝 To-Do CLI")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            title = input("Enter task title: ").strip()
            todo.add_task(title)
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            index = int(input("Enter task number to complete: ")) - 1
            todo.complete_task(index)
        elif choice == "4":
            index = int(input("Enter task number to delete: ")) - 1
            todo.delete_task(index)
        elif choice == "5":
            keyword = input("Enter keyword to search: ").strip()
            todo.search_tasks(keyword)
        elif choice == "6":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    menu()