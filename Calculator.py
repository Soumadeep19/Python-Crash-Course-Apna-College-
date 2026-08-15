a = float(input("Enter the 1st number: "))
b = float(input("Enter the 2nd number: "))
operator= (input("ENTER THE OPERATOR (+,-,/,*,%,^) THAT YOU WANT TO PERFORM: "))

if(operator == '+'):
    print("THE RESULT IS ", a+b)
elif(operator == '-'):
    print("THE RESULT IS ", a-b)
elif(operator == '/'):
    print("THE RESULT IS ", a/b)
elif(operator == '*'):
    print("THE RESULT IS ", a*b)
elif(operator == '%'):
    print("THE RESULT IS ", a%b)
elif(operator == '^'):
    print("THE RESULT IS ", a**b)
else:
    print("INVALID OPERATOR ENTERED")

print("THANK YOU FOR USING IT")


