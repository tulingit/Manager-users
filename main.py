import json
import os

path = r"D:\Project-for-git\test\user.json"

def check_file():
    if not os.path.exists(path):
        with open (path, "w", encoding="utf-8") as file:
            json.dump([], file)

def load_users():
    with open (path, "r", encoding="utf-8") as file:
        return json.load(file)

def save_users(users):
    with open (path, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)

def find_user(users, name):
    for user in users:
        if user["name"] == name:
            return user
    return None

def show_users(users):
    for user in users:
        print(f"{user['name']}, {user['age']}, {user['city']}")

def input_age():
    while True:
        try:
            add_age = int(input("Введите возраст человека (например, 22): "))
            return add_age
        except ValueError:
            print("Ошибка! Введите целое число, например 22.")

def add_users(users):
    add_name = input("Введите имя человека (например, Anna): ")
    add_age = input_age()
    add_city = input("Введите город проживания человека (например, Moscow):")
    add_user = {"name": add_name, "age": add_age, "city": add_city}
    len_add_user = len(users)
    users.append(add_user)
    save_users(users)
    if len(users) > len_add_user:
        print("Пользователь успешно добавлен")
    else:
        print("Ошибка! Пользователя не удалось добавить!")

def remove_users(users):
    remove_user = input("Введите имя человека, которого нужно удалить (например, Anna): ")
    delete_user = find_user(users, remove_user)
    if delete_user is not None:
        users.remove(delete_user)
        save_users(users)
        print(f"Пользователь {remove_user} удалён")
    else:
        print("Пользователь не найден!")

def filter_age_users(users):
    filter_age = int(input("Введите возраст человека для фильтрации (например, 22): "))
    found = False
    for user in users:
        if user["age"] == filter_age:
            print(f"Возрасту {filter_age} года/лет соответствует: {user}")
            found = True
    if not found:
        print(f"Пользователей возрастом {filter_age} года/лет не обнаружено!")

check_file()
users = load_users()

while True:
    print("\n1. Показать всех")
    print("2. Найти пользователя")
    print("3. Добавить пользователя")
    print("4. Удалить пользователя")
    print("5. Отфильтровать по возрасту")
    print("6. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        print("Все пользователи:")
        show_users(users)

    elif choice == "2":
        name = input("Введите имя: ")
        user = find_user(users, name)
        if user is not None:
            print("Пользователь найден:", user)
        else:
            print(f"Пользователь {name} не найден!")
    
    elif choice == "3":
        add_users(users)
    
    elif choice == "4":
        remove_users(users)

    elif choice == "5":
        filter_age_users(users)

    elif choice == "6":
        break
