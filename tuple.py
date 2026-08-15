# Tuples are defined in ( . . . . . . ) or within no parenthesis.
# Tuple = Ordered + Immutable + Indexed + Allows Duplicates + Heterogeneous

marks= (10,10,30,40,50,60,70,"soumadeep")    #Allows Different Data Types
print(marks,"\n",len(marks),"\n",type(marks))

#append() and remove() operation is not possible in TUPLE
#marks[3] = 100

#access based on index
print(marks[0])
print(marks[-1])
print(marks[1:5])

# count no. of occurences of a value in tuple.
print(marks.count("Soumadeep"))
print(marks.count("soumadeep"))

# we can also print the index of a value in tuple
print(marks.index(10))       #if it is present more than 1 time, then only the 1st time appeared index will be returned.
print(marks.index(40))
print(marks.index("soumadeep"))

marks2 = 1,2,3,4,5,6,6,7,8,'soumadeep',1,2,1
print(marks,"\n",len(marks),"\n",type(marks))