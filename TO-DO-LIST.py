tasks = []

while True:
    print("\n1. Add a task")
    print("2. View tasks")
    print("3. Complete a task")
    print("4. Quit")
    
    user_choice = input("What would you like to do? ")
    
    if user_choice == "1":
        new_task = input("Enter the task: ")
        tasks.append(new_task)
        print("Task added.")
        
    elif user_choice == "2":
        print("\nYour tasks:")
        if not tasks:
            print("You have no tasks.")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")
                
    elif user_choice == "3":
        try:
            task_to_complete = int(input("Enter the number of the task to complete: "))
            if 1 <= task_to_complete <= len(tasks):
                completed = tasks.pop(task_to_complete - 1)
                print(f"Completed: {completed}")
            else:
                print("That number is not on the list.")
        except ValueError:
            print("Please enter a valid number.")

    elif user_choice == "4":
        print("Goodbye!")
        break
        
    else:
        print("Invalid choice, please try again.")