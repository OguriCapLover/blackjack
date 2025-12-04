"""
Filename: <>
Author: <Lastname, Firstname>
Created: <MM/DD/YYYY>
Instructor: Holtslander
"""

from random import randint

num = randint(1,13)

if num > 10:
    num = 10

if num == 1:
    ace = input("Do you want a 1 or 11?\n")
    if ace == 1:
        print("Okay! You have a 1 now")
        num = 1
    else:
        print("Okay! You have an 11 now")
        num = 11


# print(f"you got {num}")
play = input(f"You got {num}. Do you wanna hit or stand?")

while play == "hit":
    num1 = randint(1,13)
    print(f"{num1}+{num}")



