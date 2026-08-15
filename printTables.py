n = int(input("ENTER THE NUMBER THAT YOU WANT TO CHECK: "))
print("THE TABLES OF ",n," ARE :-")

for i in range (1,10+1):
    print(n," * ",i,"=",n*i)
    i=i+1
