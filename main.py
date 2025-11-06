## This is a sample Python script.
#Number Guessing Game — The program picks a random number, and you guess until correct.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import random
print("Please pick a number from 1 to 10")
sys_choice=random.randint(1,10)
print(sys_choice)
user_guess=int(input('kindly guess the number'))
while sys_choice != user_guess:
        user_guess = int(input('kindly give another number'))
print(f"Congrats You have guess it correctly.System Pick Number is {sys_choice} and You Picked Guess Number is {user_guess}")



