with open('text.txt', 'w', encoding='utf-8') as file:
    lines = [
        "У лукоморья дуб зеленый",
        "Златая цепь на дубе том:",
        "И днем и ночью кот ученый всё ходит по цепи кругом",
        "Идет направо — песнь заводит",
        "Налево — сказку говорит."
    ]

    for line in lines:
        file.write(line + '\n')

with open('text.txt', 'r', encoding='utf-8') as file:
    content = file.readlines()

content = [line.rstrip('\n') for line in content]

line_count = len(content)
print(f"Количество строк в файле: {line_count}")

word_count = 0
for line in content:
    words = line.split()
    word_count += len(words)

print(f"Количество слов в файле: {word_count}")