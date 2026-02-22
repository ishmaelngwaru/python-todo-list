task = []
command = " "

while command != "quit":
    print("=== python to-do list ===")
    print("choose a number for your option")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    userInput = int(input(">"))

    if userInput == 1 :
        addTask = input("Add Task: ").lower()  
        task.append(addTask)
        print("Task Added")
        
    elif userInput == 2 :
        print(task)

    elif userInput == 3 :
        print(task)
        removeTask = int(input("choose index to remove: "))
        task.pop(removeTask)
        print("Task Removed!!")
        
    elif userInput == 4 :
        command = "quit"
        
