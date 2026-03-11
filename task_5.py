import os
import json

LIBRARY_FILE = 'resource/library.json'

def create_initial_data():

    initial_books = [
        {
            "id": 1,
            "title": "Мастер и Маргарита",
            "author": "Булгаков",
            "year": 1967,
            "available": True
        },
        {
            "id": 2,
            "title": "Преступление и наказание",
            "author": "Достоевский",
            "year": 1866,
            "available": False
        }
    ]

    with open(LIBRARY_FILE, 'w', encoding='utf-8') as file:
        json.dump(initial_books, file, ensure_ascii=False, indent=4)


def load_books():


    if not os.path.exists(LIBRARY_FILE):
        create_initial_data()

    with open(LIBRARY_FILE, 'r', encoding='utf-8') as file:
        books = json.load(file)

    return books


def save_books(books):

    with open(LIBRARY_FILE, 'w', encoding='utf-8') as file:
        json.dump(books, file, ensure_ascii=False, indent=4)

    print("Данные сохранены в файл!")


def show_all_books(books):

    if not books:
        print("\nВ библиотеке нет книг!")
        return

    print("\n" + "=" * 90)
    print(f"{'ID':<5} {'Название':<30} {'Автор':<20} {'Год':<6} {'Статус':<10}")
    print("=" * 90)

    for book in books:
        status = "Доступна" if book['available'] else "Выдана"

        print(f"{book['id']:<5} {book['title']:<30} {book['author']:<20} "
              f"{book['year']:<6} {status:<10}")

    print("=" * 90)


def search_books(books):


    print("\n--- Поиск книг ---")
    print("1. Поиск по названию")
    print("2. Поиск по автору")

    choice = input("Выберите тип поиска (1-2): ").strip()

    found_books = []

    if choice == '1':
        search_term = input("Введите название книги: ").strip().lower()
        for book in books:
            if search_term in book['title'].lower():
                found_books.append(book)

    elif choice == '2':
        search_term = input("Введите автора: ").strip().lower()
        for book in books:
            if search_term in book['author'].lower():
                found_books.append(book)

    else:
        print("Неверный выбор!")
        return

    if found_books:
        print(f"\nНайдено книг: {len(found_books)}")
        show_all_books(found_books)
    else:
        print("\nКниги не найдены!")


def get_next_id(books):

    if not books:
        return 1

    max_id = max(book['id'] for book in books)
    return max_id + 1


def add_book(books):

    print("\n--- Добавление новой книги ---")

    title = input("Введите название книги: ").strip()
    author = input("Введите автора: ").strip()

    while True:
        try:
            year = int(input("Введите год издания: "))
            if year > 0 and year <= 2026:
                break
            else:
                print("Пожалуйста, введите корректный год (1-2026)")
        except ValueError:
            print("Ошибка! Введите число.")

    new_book = {
        "id": get_next_id(books),
        "title": title,
        "author": author,
        "year": year,
        "available": True  # Новая книга всегда доступна
    }

    books.append(new_book)
    print(f"\nКнига '{title}' успешно добавлена с ID: {new_book['id']}")

    return books


def change_book_status(books):

    print("\n--- Изменение статуса книги ---")

    show_all_books(books)

    try:
        book_id = int(input("\nВведите ID книги: "))
    except ValueError:
        print("Ошибка! Введите число.")
        return books

    found_book = None
    for book in books:
        if book['id'] == book_id:
            found_book = book
            break

    if not found_book:
        print(f"Книга с ID {book_id} не найдена!")
        return books

    current_status = "доступна" if found_book['available'] else "выдана"
    print(f"\nКнига: '{found_book['title']}'")
    print(f"Текущий статус: {current_status}")

    found_book['available'] = not found_book['available']

    new_status = "доступна" if found_book['available'] else "выдана"
    print(f"Статус изменен на: {new_status}")

    return books


def delete_book(books):

    print("\n--- Удаление книги ---")

    show_all_books(books)

    try:
        book_id = int(input("\nВведите ID книги для удаления: "))
    except ValueError:
        print("Ошибка! Введите число.")
        return books

    book_to_delete = None
    for book in books:
        if book['id'] == book_id:
            book_to_delete = book
            break

    if not book_to_delete:
        print(f"Книга с ID {book_id} не найдена!")
        return books

    print(f"\nКнига: '{book_to_delete['title']}' ({book_to_delete['author']})")
    confirm = input("Вы уверены, что хотите удалить эту книгу? (д/н): ").strip().lower()

    if confirm in ['д', 'yes', 'y', 'да']:
        books = [book for book in books if book['id'] != book_id]
        print(f"Книга удалена!")
    else:
        print("Удаление отменено.")

    return books


def export_available_books(books):

    print("\n--- Экспорт доступных книг ---")

    available_books = [book for book in books if book['available']]

    if not available_books:
        print("Нет доступных книг для экспорта!")
        return

    with open('available_books.txt', 'w', encoding='utf-8') as file:
        file.write("СПИСОК ДОСТУПНЫХ КНИГ\n")
        file.write("=" * 50 + "\n")
        file.write(f"{'ID':<5} {'Название':<30} {'Автор':<20}\n")
        file.write("=" * 50 + "\n")

        for book in available_books:
            file.write(f"{book['id']:<5} {book['title']:<30} {book['author']:<20}\n")

        file.write("=" * 50 + "\n")
        file.write(f"Всего доступных книг: {len(available_books)}")

    print(f"Экспортировано {len(available_books)} книг в файл 'available_books.txt'")


def show_menu():

    print("\n" + "=" * 50)
    print("СИСТЕМА УЧЕТА КНИГ В БИБЛИОТЕКЕ")
    print("=" * 50)
    print("1. Просмотр всех книг")
    print("2. Поиск книг")
    print("3. Добавить новую книгу")
    print("4. Изменить статус книги")
    print("5. Удалить книгу")
    print("6. Экспорт доступных книг")
    print("7. Выход")
    print("=" * 50)


def main():

    books = load_books()
    print(f"Загружено книг: {len(books)}")

    while True:
        show_menu()

        choice = input("Выберите действие (1-7): ").strip()

        if choice == '1':
            show_all_books(books)

        elif choice == '2':
            search_books(books)

        elif choice == '3':
            books = add_book(books)
            save_books(books)

        elif choice == '4':
            books = change_book_status(books)
            save_books(books)

        elif choice == '5':
            books = delete_book(books)
            save_books(books)

        elif choice == '6':
            export_available_books(books)

        elif choice == '7':
            break

        else:
            print("\nОшибка! Введите число от 1 до 7.")


if __name__ == "__main__":
    main()