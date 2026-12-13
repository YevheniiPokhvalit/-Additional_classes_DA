# Вводь цілі числа. Повторюємо запит для значень поза діапазоном.
grade = int(input("Оцінка від 1 до 12: "))
entries = 1

while grade < 1 or grade > 12:
    print("Оцінка має бути від 1 до 12.")
    grade = int(input("Спробуй ще раз: "))
    entries = entries + 1

print(f"Прийнято оцінку: {grade}")
print(f"Введень: {entries}")
