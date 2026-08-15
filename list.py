# List is denoted by [ . . . . . ]
# List = Ordered + Mutable + Indexed + Allows Duplicates + Heterogeneous + Dynamic

marks = [90,80,95,90,90,34,87,'A','Absent']   #Allows different data types

print(marks)
print(type(marks))
print(len(marks))

marks[0]= 1000     # List is Mutable.  0th index value is changed completely.

print(marks)
print(marks[2])
print(marks[-1])   # Supports Negative Indexing.
print(marks[-2])   # Prints Second Largest Element.


#Slicing a List 
#List[st:end]
print(marks[0:3])
print(marks[-3:-1])
print(marks[1:])
print(marks[:2]) 

for i in marks:
    print(i)


#how to add some value at the end of list
marks.append("result")
print(marks)

#how to add a value at some specific index of any list
marks.insert(3, "Soumadeep")
print(marks)

#how to check a value is present in List or not.
print(77 in marks)    #returns either true or false
print("Soumadeep" in marks)
print("soumadeep" in marks)
      
#how to clear a list 
marks.clear()
print("Empty :",marks, len(marks))