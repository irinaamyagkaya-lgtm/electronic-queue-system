from collections import deque

queue = deque()
number = 0

def create_ticket():
    global number
    number += 1
    ticket = f"A{number:03d}"
    queue.append(ticket)
    print("Ваш талон:", ticket)

def call_client():
    if queue:
        print("Приглашается:", queue.popleft())
    else:
        print("Очередь пуста")

def show_queue():
    print("Текущая очередь:", list(queue))

if __name__ == "__main__":
    while True:
        print("\nЭЛЕКТРОННАЯ ОЧЕРЕДЬ")
        print("1. Получить талон")
        print("2. Вызвать посетителя")
        print("3. Показать очередь")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            call_client()
        elif choice == "3":
            show_queue()
        elif choice == "4":
            break
        else:
            print("Неверная команда")