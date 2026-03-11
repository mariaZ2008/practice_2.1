def analyze_students():
    import os

    file_path = os.path.join('resource', 'students.txt')

    if not os.path.exists(file_path):
        print(f"Файл {file_path} не найден!")
        return

    students = {}
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if line:
                name, grades_str = line.split(':')
                grades = [int(grade) for grade in grades_str.split(',')]
                avg_grade = sum(grades) / len(grades)
                students[name] = avg_grade

    if not students:
        print("Нет данных о студентах")
        return

    with open('result.txt', 'w', encoding='utf-8') as file:
        for name, avg_grade in students.items():
            if avg_grade > 4.0:
                file.write(f"{name}: {avg_grade:.2f}\n")

    best_student = max(students.items(), key=lambda x: x[1])

    print(f"Студент с наивысшим средним баллом: {best_student[0]}")
    print(f"Средний балл: {best_student[1]:.2f}")

    print("\nСтуденты со средним баллом выше 4.0 (записаны в result.txt):")
    for name, avg_grade in students.items():
        if avg_grade > 4.0:
            print(f"{name}: {avg_grade:.2f}")


if __name__ == "__main__":
    analyze_students()  