tasks = []
def show_menu():
    print("DAILY TASK MANAGER")
    print("1.vazifa qo'shish")
    print("2.Vazifalarni ko'rish")
    print("3.Vazifalarni belgilandi deb chiqarish")
    print("4.Chiqish")

def add_task():
    task = input("Vazifani kiriting:")
    new_task= {"name": task,"completed": False}
    tasks.append(new_task)

    print("Vazifa muvaffaqiyatli qo'shildi")

def show_tasks():
    if  not tasks:
        print("Hozirvha vazifalar yo'q")
        return
    print("Vazifalar ro'yxati")

    for index, task in enumerate(tasks,start=1):
        if task["completed"]:
            status = "Bajarildi"
        else:
            status = "Bajarilmadi"

            
def complete_task():
    if not tasks:
        print("vazifalar mavjud emas")
        return
    for index, task in enumerate(tasks,start=1):
        print(f"{index}.{task['name']}")
    choice = int(input("Bajarilgan vazifa raqami:"))
    if 1 <= choice <= len(tasks):
       tasks[choice-1]["completed"]=True
       print("Vazifa bajarildi")
    else:
        print("Noto'ri raqam")


while True:
    show_menu()
    choice = input("Tanlovni kiriting:")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        print("Dastur tugadi")
        break
    else:
        print("Noto'g'ri tanlov")



