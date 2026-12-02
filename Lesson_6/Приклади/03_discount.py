# Вводь невід’ємну суму; десятковий розділювач — крапка.
subtotal = float(input("Сума покупки, грн: "))

# Починаємо з найбільшого порога; знижки не додаються.
if subtotal >= 1000:
    discount_percent = 10
elif subtotal >= 500:
    discount_percent = 5
else:
    discount_percent = 0

discount = subtotal * discount_percent / 100
total = subtotal - discount

print(f"Знижка: {discount_percent}%")
print(f"Сума знижки: {discount:.2f} грн")
print(f"До сплати: {total:.2f} грн")
