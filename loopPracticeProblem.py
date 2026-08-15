#Take two integers as input. Find and print the 1st number between 1 and 1000 that is divisible by both the input numbers. 
#LCM

n1 = int(input('ENTER THE 1ST NUMBER: '))
n2 = int(input('ENTER THE 2ND NUMBER: '))

for i in range(1,1001):
    if(i%n1==0) and (i%n2==0):
        print(i)
        break