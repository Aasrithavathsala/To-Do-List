tasks = []

def add_tasks():
    task1 = input("Enter a task you want to add to list : ")
    for task in tasks:
        if task.lower() == task1.lower():
            print("Choice is already noted in the list.")
            return
        
    tasks.append(task1)
    print("Task added successfully!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available!")
        return 
    for index, task in enumerate(tasks, start=1):
        print(index,".",task)
    

def remove_tasks():
    task2 = input("Enter a task you want to remove from the list: ")
    for task in tasks:
        if task.lower() == task2.lower():
            tasks.remove(task)
            print("Task removed successfully!")
            return
        
    print("Task was not there in the list to begin with..")


def display_menu():
    print("""
          ==== TO DO LIST ====
          1. Add task
          2. View tasks
          3. Remove task
          4. Exit
           """ )
def main():
    while(1):
        display_menu()
        n = int(input('Enter your choice : '))

        if n == 1:
            add_tasks()
        elif n == 2:
            view_tasks()
        elif n == 3:
            remove_tasks()
        elif n == 4:
            print("Final check-list : ")
            view_tasks()
            print("Exiting the list..")
            break
        else:
            print("Not a valid choice :o")
            

         
main()