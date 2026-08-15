# Check all prime numbers between 1 and 100

print("The prime numbers are:")

for i in range(2, 101):      # Prime numbers start from 2
    count = 0                # Reset factor count for each number

    for j in range(1, i + 1):
        if i % j == 0:
            count += 1

    if count == 2:
        print(i)




       
