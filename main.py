tasks = []


def menu():
    print("\n====== TO-DO LIST ======")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Mark Task as Completed")
    print("5. Save Tasks")
    print("6. Count Task")
    print("7. Search Task")
    print("8. Load Task")
    print("9. Exit")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n" + "=" * 10 + " TO-DO TASKS " + "=" * 10)

    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{i}.{task['Task']} {status} ")

def add_task():
    new_task = input("Enter a new task: ").strip()
    if new_task.lower() in [task["Task"].lower() for task in tasks]:
        print("Duplicate task")
        return
    task = {
        "Task": new_task,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully")

def remove_task():
    if not tasks:
        print("Task list is empty")
        return
    view_tasks()
    try:
        del_num= int(input("Enter task number"))
        if del_num < 1 or del_num > len(tasks):
            print("Task does not exist")
            return
        tasks.pop(del_num-1)
        print("Task deleted successfully")
    except ValueError:
        print("Invalid task number")

def mark_completed():
    if not tasks:
        print("No task available")
        return
    view_tasks()
    try:
        choice = int(input("Enter a number: "))
        if choice < 1 or choice > len(tasks):
            print("Task does not exist")
            return
        task=tasks[choice-1]
        if task["completed"]:
            print("Task already completed")
            return
        task["completed"] = True
        print("Task marked as completed ✓ ")
    except ValueError:
        print("Enter a Valid number")

def save_task():
    with open("Todo.txt", "w") as file:
        for task in tasks:
            file.write("\n"+"=" * 10 + "=" * 10 )
            file.write(f"Task : {task['Task']} \n")
            file.write(f"completed : {task['completed']}\n\n")
        print("Task saved successfully")
def count_task():
    for task in tasks:
        total =len(tasks)
        completed = 0
        pending =0
        if task["completed"]:
            completed+=1
        else:
            pending+=1
        print(f"Total : {total}\n")
        print(f"completed : {completed}\n")
        print(f"pending : {pending}\n")
def search_task():
    search = input("Enter a task: ").strip()
    found = False
    for task in tasks:
        if task["Task"].lower()== search.lower():
            print("\n Task found")
            for key,value in task.item():
                print(f"{key}:{value}")
            found = True
            break
    if not found:
        print("Task not found")

def load_tasks():
    try:
        with open("Todo.txt", "r") as file:
            print("\n====== SAVED TASKS ======\n")

            for line in file:
                print(line.strip())

    except FileNotFoundError:
        print("No saved tasks found.")

while True:
    menu()
    try:
        choose = int(input("Enter a number: "))
        if choose== 1:
            view_tasks()
        elif choose==2:
            add_task()
        elif choose==3:
            remove_task()
        elif choose == 4 :
            mark_completed()
        elif choose==5:
            save_task()
        elif choose==6:
            count_task()
        elif choose==7:
            search_task()
        elif choose==8:
            load_tasks()
        else:
            print("Goodbye !")
            break
    except ValueError:
        print("Please choose a valid number")
