# conditional statements are: if, elif & else statements.


age = int(input("ENTER YOUR AGE: "))


if (age>=18):
    print("YOU ARE ELIGIBLE TO VOTE")   # this spacing of 4spaces inside the if block is called INDENTATION.
    print("BRING YOUR AADHAR CARD")

elif (age<3 or age==3):
    print("YOU ARE CHILD")    # this spacing of 4spaces inside the else-if block is called INDENTATION.
    print("go to school")

else:
    print("NOT ELIGIBLE TO VOTE")   # this spacing of 4spaces inside the else block is called INDENTATION.
    print("GO HOME")



print("END OF IF-ELSE BLOCK")   ## this is outside the if-else block. 