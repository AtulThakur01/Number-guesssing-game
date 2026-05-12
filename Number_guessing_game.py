#number guessing game
import random
num=random.randint(1,100)
tries=0

while True:
    user=int(input("Guess a number between 1 and 100"))
    tries+=1
    if user==num:
        print("congratulations you found")
        break
    elif user>num:
        print("sorry need to go lower")
    elif user<num: 
        print("sorry need to go little bit upper")
    