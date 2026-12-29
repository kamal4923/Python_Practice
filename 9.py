correct_pin = "1234"
max_attempts = 3

for attempt in range(1, max_attempts + 1):
    entered_pin = input(f"Attempt {attempt}/{max_attempts} - Enter ATM PIN: ").strip()

    if entered_pin == correct_pin:
        print("PIN accepted. Access granted.")
        break
    else:
        remaining = max_attempts - attempt
        if remaining > 0:
            print(f"Incorrect PIN. {remaining} attempt(s) left.")
else:
    print("3 failed attempts. Card blocked / alert triggered.")
