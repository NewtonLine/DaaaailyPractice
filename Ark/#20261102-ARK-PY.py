#20261102-ARK-PY

import random

name = input("Please enter your name: ")
score = 0

while True:
    try:
        value = int(input("Please enter your value (2-12): "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if 2 <= value <= 12:
        break

    print("Please enter a number from 2 to 12.")

print(f"Welcome, {name}!")
print("Answer five multiplication questions.")

for num in range(5):
    b = random.randrange(0, 10)
    actanswer = value * b

    while True:
        try:
            uranswer = int(input(f"{value} X {b} = "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 0 <= uranswer <= 144:
            break

        print("Please enter a number from 0 to 144.")

    if uranswer == actanswer:
        score += 1
    else:
        
        if uranswer < actanswer:
            print(f"{name} your answer is too small")
        else:
            print(f"{name} your answer is too large")




print(f"{name}, your score is {score}/5")

if score == 5:
    print("Well done, full marks!")
else:
    print("Have another practice")
