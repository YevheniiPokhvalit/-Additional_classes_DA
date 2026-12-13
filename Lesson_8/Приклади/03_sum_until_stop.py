# Команду перевіряємо до перетворення на число.
total = 0
count = 0

while True:
    raw_value = input("Ціле число або стоп: ").strip().lower()
    if raw_value == "стоп":
        break
    number = int(raw_value)
    total = total + number
    count = count + 1

print(f"Сума: {total}")
print(f"Кількість чисел: {count}")
