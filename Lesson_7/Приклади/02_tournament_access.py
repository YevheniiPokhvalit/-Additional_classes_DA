# Навчальне правило: вік 12–17 та реєстрація або запрошення.
age = int(input("Вік цілим числом: "))
registration = input("Є реєстрація? так/ні: ").strip().lower()
invitation = input("Є запрошення? так/ні: ").strip().lower()

is_registered = registration == "так"
has_invitation = invitation == "так"
can_join = age >= 12 and age <= 17 and (is_registered or has_invitation)

if can_join:
    print("Участь дозволено.")
else:
    print("Участь не дозволено.")
