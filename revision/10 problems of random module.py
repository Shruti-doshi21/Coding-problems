#problem 1: random int from 1 -100
import random

num = random.randint(1, 100)
print(num)

#problem 2: random float between 0 -1
import random

f = random.random()
print(f)

#problem 3: random float between 10.5 -20.5
import random

num = random.uniform(10.5, 20.5)
print(num)

#problem 4: random element from list
import random

lst = ['a', 'r', 'g']
choice = random.choice(lst)
print(choice)

#problem 5: shuffle elements of list
import random

lst = ['a', 'r', 'g']
random.shuffle(lst)
print(lst)

#problem 6:3 unique elments from list
import random

lst = [1, 2, 3, 4, 5, 6]
choice = random.choices(lst, k =3)
print(choice)\

#problem 7: simulate rolling dice
import random

result = random.randint(1, 6)
print("Dice rolled : ", result)

#problem 8: coin tossing simulation
import random

outcome = ['head', 'tail']
coin = random.choice(outcome)
print(f"{coin.title()} is shown after tossing coin")

#problem 9: create a random 6 digit otp
import random

otp = random.randint(100000, 900000)
print("Your otp is ", otp)

#problem 10: program that generates random num and ask user to gess that num
import random

num = random.randint(1, 10)
guess = int(input("Guess a number between 1 -10: "))
if num == guess:
    print("You have correctly guessed the number!!")
else:
    print("Sorry, try again.")