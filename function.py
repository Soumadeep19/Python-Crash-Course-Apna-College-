# def is used to define a user-defined function.

def gst(price):     #price is parameter which is passed.
    print(price*0.18)

price = int(input('ENTER THE PRICE OF PRODUCT: '))

print('THE GST OF', price, 'will be: ')
gst(price)   #function calling & here price is argument.




# IN-BUILT FUNCTIONS :- 
print('HELLO')   # print is a function
print(min([1,2,3,4,5,6,7,-1]))   #  min -> function
print(max([1,2,3,4,5,6,7,8,9,0]))  #  max -> function


# MODULE FUNCTIONS :- modules are a collection of related classes, variables, and functions. eg: random,math,etc

import math
from math import log2
print(dir(math))   # dir means all the functions present in the math function.

print(math.sqrt(25))
print(log2(16 ))


import random
print(random.random())   #random.random() generates any random no. between 0 and 1 where 0 , 1 is not included.
print(random.randint(1,7))  #generates random int number between a and b where a and b is also included.

