import random
print("Please pick a number from 1 to 10")
sys_choice=random.randint(1,10)
print(sys_choice)
user_guess=int(input('kindly guess the number'))
while sys_choice != user_guess:
        user_guess = int(input('kindly give another number'))
print(f"Congrats You have guess it correctly.System Pick Number is {sys_choice} and You Picked Guess Number is {user_guess}")




