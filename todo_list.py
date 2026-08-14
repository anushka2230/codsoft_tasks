#=========================================
#Project Name : To-Do List
#Created By : Anushka Kanoujiya
#Internship : Codsoft Python programming
#Description : A simple To-Do List program
#To add, view and remove tasks.
#===============================================
#Create an empty list
tasks = []

#Start the program
while True:
    print("\n" + "=" * 35)
    print("           TO-DO LIST")
    print("=" * 35)

    print("1. Add Task")
    print("2. View Task")
    print("3. Remove Task")
    print("4. Exit")

    #Take user"s choice
    choice = input("Please Enter your choice(1-4) : ")

    #Add a task
    if choice == "1":
        task = input("Please Enter the task: ")
        tasks.append(task)
        print("Task added successfully!")

    #View all tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No Tasks available.")
        else:
            print("\nYour Tasks : ")
            for i in range(len(tasks)):
                print(f"{i + 1}.{tasks[i]}")
    #Remove a task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
                remove  = int(input("Please Enter task number to remove:"))
                if i<= remove <= len(tasks):
                    tasks.pop(remove-1)
                    print("Task removed successfully!")
                else:
                    print("Invalid task number.")
    #Exit the program
    elif choice == "4":
        print("Thank you for using the To-Do List.")
        break
    #Invalid input
    else:
        print("Invalid choice! Please try again.")