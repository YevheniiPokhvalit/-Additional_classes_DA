# Порівнюємо числові значення, а не текст, отриманий через input().
first = int(input("Перше ціле число: "))
second = int(input("Друге ціле число: "))

if first > second:
    print(f"Більше число: {first}")
elif first < second:
    print(f"Більше число: {second}")
else:
    print("Числа рівні.")
