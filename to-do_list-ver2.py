def menu_add(tasks_line):
    for index, task in enumerate(tasks_line, start=1 ):
                status = task["done"]
                if status == True:
                    icon = "[X]"
                else:
                    icon = "[ ]"
                task_text = task["name"]
                print(f"{index}. {icon} {task_text}")

# Объявляю список 
tasks = []

# Начало цикла 
while True:
    # Меню консольного приложения 
    print("\n1. Показать все задачи")
    print("2. Добавить новую задачу")
    print("3. Удалить задачу")
    print("4. Отметить задачу как выполненную")
    print("5. Редактировать задачу")
    print("6. Выйти")

    # Ввод пользователя 
    try:
        number = int(input("Выбранный пункт: "))
    except ValueError:
        print('Ошибка! Введите число!')
        continue
    
    #Обработка запроса

    # Показ задач
    if number == 1:
        if not tasks:
            print('Список пуст!')
        else:
            menu_add(tasks)
    # Новая задача
    elif number == 2:
        new_task_text = input("Введите задачу: ")
        new_task = {
            "name": new_task_text,
            "done": False
        }
        tasks.append(new_task)
        print('Задача добавлена!')

    #Удалить задачу
    elif number == 3:
        if not tasks:
            print("Список пуст!")
        else:
            menu_add(tasks)
            # Обработчик ошибок
            try:
                delete_number = int(input('Введите номер: '))
            except ValueError:
                print('Ошибка! Нужно ввести число, а не текст!')
                continue
            index_delete_number = delete_number - 1
            if 0 <= index_delete_number < len(tasks):
                delete_tasks = tasks.pop(index_delete_number)
                print(f'Задача', {delete_tasks["name"]},'удалена.')

    #Отметить задачу как выполненную
    elif number == 4:
        if not tasks:
            print('Список пуст')
        else:
            menu_add(tasks)
            try:
                tasks_true = int(input("Введите номер задачи: "))
            except ValueError:
                print('Ошибка!Введите число!')
                continue
            
            index_tasks_true = tasks_true - 1
            if 0 <= index_tasks_true < len(tasks):
                tasks[index_tasks_true]["done"] = not tasks[index_tasks_true]["done"]
                print(f"Статус задачи '{tasks[index_tasks_true]['name']}' изменен!")
            else:
                print("Ошибка! Задачи с таким номером не существует.")

    #Редактировать задачу
    elif number == 5:
        if not tasks:
            print('Список пуст!')
        else:
            menu_add(tasks)
            task_text = int(input("Введите номер задачи: "))

        index_tasks_text = task_text - 1
        if 0 <= index_tasks_text < len(tasks):
            new_tasks_text = input("Введите новый текст задачи: ")
            tasks[index_tasks_text]["name"] = new_tasks_text
            print("Текст задачи успешно изменен!")
        else:
            print('Ошибка! Задачи с таким номером не существует!')
            
    
    #Завершение работы цикла
    elif number == 6:
        print("Программа завершена. Удачного дня")
        break
    else:
        print('Введите корректный номер!')