health = 100
inventory = []
password = "меч"

def show_status():
    print("\nЗдоровье:", health)
    print("Инвентарь:", inventory)

def game():
    global health

    print("Ты проснулся возле таинственного замка.")
    print("Твоя цель - найти сокровище!")

    while health > 0:
        print("\nЧто будешь делать?")
        print("1 - Войти в замок")
        print("2 - Осмотреть лес")
        print("3 - Посмотреть инвентарь")
        print("4 - Выйти из игры")

        choice = input("Твой выбор: ")

        if choice == "1":
            print("\nПеред тобой стоит стражник.")
            answer = input("Назови пароль: ")

            if answer == password:
                print("Пароль верный! Ты прошёл.")
                inventory.append("Золотой ключ")
            else:
                print("Неверный пароль!")
                health -= 20

        elif choice == "2":
            print("\nТы нашёл аптечку!")
            if "Аптечка" not in inventory:
                inventory.append("Аптечка")
                print("Аптечка добавлена в инвентарь.")
            else:
                print("Здесь больше ничего нет.")

        elif choice == "3":
            show_status()

            if "Аптечка" in inventory:
                use = input("Использовать аптечку? да/нет: ")
                if use == "да":
                    health = min(100, health + 30)
                    inventory.remove("Аптечка")
                    print("Здоровье восстановлено!")

        elif choice == "4":
            print("Ты завершил игру.")
            break

        else:
            print("Неверный выбор!")

        if "Золотой ключ" in inventory:
            print("\nТы открыл сокровищницу!")
            print("ПОБЕДА! Ты нашёл сокровище!")
            break

        if health <= 0:
            print("Здоровье закончилось. Игра окончена.")
            break

game()
