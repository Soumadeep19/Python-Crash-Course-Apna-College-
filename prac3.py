# TAKE USER_ID and PASSWORD input from 'n' no.of users and only print the UNIQUE.


unique_users = set()   # empty set is declared.
total_users = int(input('ENTER NO OF USERS: '))


while (total_users>0): 
    user_id = int(input('ENTER USER_ID which must be numerical: '))
    password = input("ENTER A STRONG PASSWORD: ")
    total_users-= 1
    unique_users.add((user_id,password))   #  Add as a tuple so the pair of ID and password is tracked together.

    

for uid,pswd in unique_users:
    print("User_id :",uid, "\t", "Password is :",pswd)