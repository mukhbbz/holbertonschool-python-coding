#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
last = abs(number) % 10
if number < 0:
    last = -last
text = f"Last digit of {number} is {last} and is"
if last > 5:
    print(f"{text} greater than 5")
elif last == 0:
    print(f"{text} 0")
else:
    print(f"{text} less than 6 and not 0")
