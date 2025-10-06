import os

def load_tasks(filename="tasks.txt"):
    """Загрузка задач из файла"""
    tasks = []
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as file:
                tasks = [line.strip() for line in file if line.strip()]
            print(f"Загружено {len(tasks)} задач из файла {filename}")
        else:
            print(f"Файл {filename} не найден. Будет создан новый список задач.")
    except Exception as e:
        print(f"Ошибка при загрузке задач: {e}")
    
    return tasks

def save_tasks(tasks, filename="tasks.txt"):
    """Сохранение задач в файл"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for task in tasks:
                file.write(task + '\n')
        print(f"Сохранено {len(tasks)} задач в файл {filename}")
    except Exception as e:
        print(f"Ошибка при сохранении задач: {e}")

def show_tasks(tasks):
    """Показать список задач"""
    if not tasks:
        print("Список задач пуст.")
        return
    
    print("\n--- Список задач ---")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print("--------------------")

def add_task(tasks):
    """Добавить задачу"""
    task_text = input("Введите текст задачи: ").strip()
    if task_text:
        tasks.append(task_text)
        print(f"Задача добавлена: {task_text}")
    else:
        print("Текст задачи не может быть пустым.")

def delete_task(tasks):
    """Удалить задачу"""
    if not tasks:
        print("Список задач пуст. Нечего удалять.")
        return
    
    show_tasks(tasks)
    
    try:
        task_num = int(input("Введите номер задачи для удаления: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Задача удалена: {removed_task}")
        else:
            print(f"Неверный номер задачи. Должен быть от 1 до {len(tasks)}")
    except ValueError:
        print("Ошибка: введите корректный номер задачи.")
    except Exception as e:
        print(f"Ошибка при удалении задачи: {e}")

def main():
    """Основная функция программы"""
    tasks = load_tasks()
    
    while True:
        print("\n=== Менеджер задач ===")
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Удалить задачу")
        print("4. Сохранить задачи")
        print("5. Загрузить задачи")
        print("6. Выход")
        
        choice = input("Выберите действие (1-6): ").strip()
        
        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            save_tasks(tasks)
        elif choice == '5':
            tasks = load_tasks()
        elif choice == '6':
            save_choice = input("Сохранить задачи перед выходом? (y/n): ").strip().lower()
            if save_choice == 'y':
                save_tasks(tasks)
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите от 1 до 6.")

if __name__ == "__main__":
    main()