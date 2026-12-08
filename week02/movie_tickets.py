# Тиждень 2: вправа 7-5, квитки в кіно (інтерактивна, запускати окремо)

while True:
    answer = input("Вік: ")
    if answer == "quit":
        break
    age = int(answer)
    if age < 3:
        print("безкоштовно")
    elif age <= 12:
        print("$10")
    else:
        print("$15")
