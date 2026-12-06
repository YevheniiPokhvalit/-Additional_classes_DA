# Оцінка має належати діапазону від 1 до 12 включно.
grade = int(input("Оцінка цілим числом: "))
is_valid = grade >= 1 and grade <= 12

print(f"У межах 1–12: {is_valid}")
if not is_valid:
    print("Оцінка поза діапазоном 1–12.")
else:
    print("Оцінка допустима.")
