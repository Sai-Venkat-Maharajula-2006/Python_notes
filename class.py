# print("Hello")

# Loops
# for, while

# for - fixed no.of iterations
# to iterate on iterable objects

'''
playlist = ['song1', 'song2', 'song3']
for song in playlist :
    print(song)
'''


emp = {'emp_id' : 591, 'name' : 'Kiran'}

# for k in emp.values():
#    print(k)
'''
for k,l in emp.items():    # for getting key value pair
    print(k,l)
'''

'''
range(10) -- 0 to 9
range(1,11) -- 1 - 10
range(1,11,2) -- 1,2,3,5,7,9
'''

# for i in range(-1,-11,-1) :
#    print(i)

'''
for i in range(5) :
    print("Hi, welcome to TASK!")
'''

# continue - to skip the current loop , break - to exit the loop

# while
'''
count=0
while count<5 :
    print(count)
    count += 1
'''

'''
# --------- GUESS THE NUMBER --------- #
key = 15
limit = 3
attempts = 0

print("Guess the number gameplay")
print("You have 3 attempts to guess the numbre")
print("Clue -- the number is betweeen 0-20")

while attempts < limit:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess == key :
        print("You win!")
        break
    elif attempts == limit :
        print("You lose!")
    else :
        print("Wrong guess, try again!")
'''

'''

import random
key = random.randint(1,20)
limit = 3
attempts = 0

print("Guess the number gameplay")
print("You have 3 attempts to guess the numbre")
print("Clue -- the number is betweeen 0-20")

while attempts < limit:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess == key :
        print("You win!")
        break
    elif attempts == limit :
        print("You lose!")
        print("Answer :", key)
    else :
        print("Wrong guess, try again!")


'''


# Modules
# a module is a python file which contains predefined reusable code
# modules are imported and used
# buit-in modules

# import statements

'''
import math
s = math.sqrt(100)   # here sqrt is not a built-in function because we are impoted but like print is built-in function
print(s)
'''

'''
from math import sqrt,factorial as fact
print(sqrt(25))
print(fact(5))
 '''

# from math import *    --> this will import evrything from math

'''
from math import *
print(floor(7.4))
print(ceil(8.2))
'''
# import datetime as dt
# print(dt.datetime.now())

'''
from time import sleep
for i in range(1,11):
    print(i)
    sleep(2)
'''

# import qrcode
# img = qrcode.make('www.amazom.in')
# img.save('amazon.png')
