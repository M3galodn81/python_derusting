import json,os


# Initialize file if there is no file present
def init_file():
    tasks = { 
        "tasks": [
          {"name": "Task 1", "done": False},
          {"name": "Task 2", "done": True}
        ]
    }

    with open("data.json", "w") as file:
        json.dump(tasks, file, indent=4)

# Read File
def read_file():
    with open("data.json","r") as file:
        read_data = json.load(file)
    return read_data

# Add tasks
def add_task(read_data,task_name):
    if not task_name.strip():
        print("!!! Task name cannot be empty")

    #Returns true if they are any tasks with the same name in the task list
    elif any(task["name"].lower() == task_name.lower() for task in read_data["tasks"]):
        print("!!! Task already exists")

    else:
        new_task = {"name": task_name, "done": False}
        read_data["tasks"].append(new_task)
    return read_data

# Delete tasks
def delete_task(read_data,task_name):
    for task in read_data["tasks"]:
        if task["name"].lower() == task_name.lower():
            print(f"!!! Task {task_name} is deleted")
            read_data["tasks"].remove(task)
            break
    else:
        print(f"!!! Task {task_name} doesn't exist in the list")
    return read_data

# Marking tasks as complete or incomplete
def mark_task(read_data,task_name,is_done):
    for task in read_data["tasks"]:
        if task["name"].lower() == task_name.lower():
            task["done"] = is_done
            break
    else:
        print(f"!!! Task {task_name} doesn't exist in the list")
    return read_data

# Saving file
def save_file(read_data):
    with open("data.json", "w") as file:
        json.dump(read_data, file, indent=4)
    print("The to-do list is saved.") 

def print_options():
    print("==============================")
    print("===       TODO LIST        ===")
    print("==============================")
    print("1) Add a task")
    print("2) Mark the task as complete")
    print("3) Mark the task as incomplete")
    print("4) Deleting a task")
    print("5) Save and Exit")
    print("==============================")


# Main Loop
def main():
    if not (os.path.exists("data.json")):
        init_file()

    data = read_file()

    while True:
        # Display every task
        for task in data["tasks"]:
            print("[✔]" if task["done"] else "[ ]" ," " ,task["name"]) 

        print_options()
        try:
            user_option = int(input("> "))
        except:
            print("!!!   Please enter the number   !!!")
            continue

        match user_option:
            case 1: # Add
                task_name = input("Enter task name you want to add: ")
                data = add_task(data,task_name)
                save_file(data)
            case 2: # Mark Complete
                task_name = input("Enter task name you want to mark as complete: ")
                data = mark_task(data,task_name,True)
                save_file(data)
            case 3: # Mark Incomplete
                task_name = input("Enter task name you want to mark as incomplete: ")
                data = mark_task(data,task_name,False)
                save_file(data)
            case 4: # Delete
                task_name = input("Enter task name you want to delete: ")
                data = delete_task(data,task_name)
                save_file(data)
            case 5: # Exit
                break
            case _:
                print("Invalid input")
    

    print("Thank you for using it")

if __name__ == "__main__":
    main()    