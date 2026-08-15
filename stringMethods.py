#In Python ,  Strings are Immutable (Not Changeable)
#Python follows 0 based indexing. 

name = "Soumadeep Putatunda "
section = 'B'
dept = "ECE"
roll_no = "001"

print(name.upper())
print(name)  #original string has not changed.
print(name.lower())
print(name)   #original string has not changed.


#find operation
print(name.find("umade"))  #return the index of the searched string's 1st letter.
print(name.find("zee"))    #zee not present in name , so return -1.

#replace operation
print(name.replace("Soumadeep","Souravee"))   #String "Soumadeep" is replaced.
print(name.replace("Zee","ZEBRA"))   #zee not present , so nothing to replace in the given "name" string.


#check for presence of any character in a string
print('S' in name) 
print('X' in name)

# check for presence of any String in a string
print("So" in name)
print("AY" in name)

#Reserved Keywords in Python :-   True, False, in, for, while, break, continue, etc