#Multiples of 3 and exit at 48

#break statement
for i in range(1,1000000,1):
    if(i>48): 
        break
    if(i%3==0):
        print(i)
print("end of the above loop")


#Multiples of 3 but skip 48
# continue statement
for i in range(1,100,1):
    if(i==48): continue
    if(i%3==0): print(i)
print("end of this loop")
    

    