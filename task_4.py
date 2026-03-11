import os
from datetime import datetime

LOG_FILE = 'resource/calculator.log'


def show_last_operations():

    if not os.path.exists(LOG_FILE):
        print("\n Файл лога еще не создан")
        return

    with open(LOG_FILE, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    if not lines:
        print("\n История операций пуста.")
        return

    print("=" * 50)
    print("ПОСЛЕДНИЕ ОПЕРАЦИИ:")

    last_lines = lines[-5:] if len(lines) >= 5 else lines

    for line in last_lines:
        print(line.strip())

    print("=" * 50)


def log_operation(operation_text):

    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] {operation_text}\n"

    with open(LOG_FILE, 'a', encoding='utf-8') as file:
        file.write(log_entry)


def clear_log():

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', encoding='utf-8') as file:
            pass
        print("\n Лог-файл успешно очищен")
    else:
        print("\n Лог-файл еще не создан.")


def get_number(prompt):

    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Ошибка! Введите корректное число.")


def get_operation():

    valid_operations = ['+', '-', '*', '/']

    while True:
        operation = input("Введите операцию (+, -, *, /): ").strip()

        if operation in valid_operations:
            return operation
        else:
            print("Ошибка! Допустимые операции: +, -, *, /")


def calculate(num1, num2, operation):

    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            return None
        else:
            return num1 / num2


def show_menu():

    print("\n" + "=" * 50)
    print(" КАЛЬКУЛЯТОР С ЛОГИРОВАНИЕМ")
    print("=" * 50)
    print("1. Выполнить операцию")
    print("2. Показать последние 5 операций")
    print("3. Очистить лог-файл")
    print("4. Выйти")
    print("=" * 50)


def main():

    show_last_operations()

    while True:
        show_menu()

        choice = input("Выберите действие (1-4): ").strip()

        if choice == '1':
            print("\n--- Ввод данных ---")

            num1 = get_number("Введите первое число: ")
            num2 = get_number("Введите второе число: ")

            operation = get_operation()

            result = calculate(num1, num2, operation)

            if result is None and operation == '/':
                print("\nОшибка! Деление на ноль невозможно.")
            else:
                operation_str = f"{num1} {operation} {num2} = {result}"

                print(f"\nРезультат: {operation_str}")

                log_operation(operation_str)
                print("Операция записана в лог.")

        elif choice == '2':
            show_last_operations()

        elif choice == '3':
            confirm = input("\nВы уверены, что хотите очистить лог? (д/н): ").strip().lower()
            if confirm == 'д' or confirm == 'yes' or confirm == 'y':
                clear_log()
            else:
                print("Очистка отменена.")

        elif choice == '4':
            break

        else:
            print("\nОшибка! Введите число от 1 до 4.")


if __name__ == "__main__":
    main()