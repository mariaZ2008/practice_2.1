import os
import csv

FILENAME = 'resource/products.csv'


def create_file_if_not_exists():
    if not os.path.exists(FILENAME):
        with open(FILENAME, 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Название', 'Цена', 'Количество'])
            writer.writerow(['Яблоки', 100, 50])
            writer.writerow(['Бананы', 80, 30])
            writer.writerow(['Молоко', 120, 20])
            writer.writerow(['Хлеб', 40, 100])
        print("Файл products.csv создан с начальными данными!")


def read_products():
    products = []
    with open(FILENAME, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)  # Пропускаем заголовки
        for row in reader:
            if row:  # Проверяем, что строка не пустая
                name = row[0]
                price = int(row[1])
                quantity = int(row[2])
                products.append([name, price, quantity])
    return products


def save_products(products):
    with open(FILENAME, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Название', 'Цена', 'Количество'])
        writer.writerows(products)
    print("Данные сохранены!")


def show_products(products):
    print("\n" + "=" * 50)
    print(f"{'Название':<15} {'Цена':<10} {'Количество':<15}")
    print("-" * 50)
    for product in products:
        print(f"{product[0]:<15} {product[1]:<10} {product[2]:<15}")
    print("=" * 50)


def add_product(products):
    print("\n--- Добавление нового товара ---")
    name = input("Введите название товара: ").strip()

    for product in products:
        if product[0].lower() == name.lower():
            print("Такой товар уже существует!")
            return products

    try:
        price = int(input("Введите цену товара: "))
        quantity = int(input("Введите количество: "))
        products.append([name, price, quantity])
        print(f"Товар '{name}' успешно добавлен!")
    except ValueError:
        print("Ошибка! Цена и количество должны быть числами.")

    return products


def search_product(products):
    print("\n--- Поиск товара ---")
    search_name = input("Введите название товара для поиска: ").strip().lower()

    found = False
    for product in products:
        if product[0].lower() == search_name:
            print("\nТовар найден:")
            print(f"Название: {product[0]}")
            print(f"Цена: {product[1]}")
            print(f"Количество: {product[2]}")
            print(f"Общая стоимость: {product[1] * product[2]}")
            found = True
            break

    if not found:
        print("Товар не найден!")


def calculate_total_value(products):
    total = 0
    print("\n--- Расчет общей стоимости склада ---")
    for product in products:
        name = product[0]
        price = product[1]
        quantity = product[2]
        item_total = price * quantity
        total += item_total
        print(f"{name}: {price} × {quantity} = {item_total}")

    print("-" * 30)
    print(f"ОБЩАЯ СТОИМОСТЬ: {total}")
    return total


def main():
    print("=== Программа учета товаров на складе ===")

    create_file_if_not_exists()

    while True:
        print("\n" + "=" * 50)
        print("Выберите действие:")
        print("1. Показать все товары")
        print("2. Добавить новый товар")
        print("3. Поиск товара по названию")
        print("4. Рассчитать общую стоимость склада")
        print("5. Выйти")
        print("=" * 50)

        choice = input("Введите номер действия: ").strip()

        products = read_products()

        if choice == '1':
            show_products(products)

        elif choice == '2':
            products = add_product(products)
            save_products(products)

        elif choice == '3':
            search_product(products)

        elif choice == '4':
            calculate_total_value(products)

        elif choice == '5':
            print("Программа завершена!")
            break

        else:
            print("Ошибка! Введите число от 1 до 5")


if __name__ == "__main__":
    main()