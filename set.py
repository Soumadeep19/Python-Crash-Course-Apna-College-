# Set is defined in {.......}
# Set is collection of unique items.
# Set = Unordered + Mutable + No Duplicates + Not Indexed + Supports Set Operations.

marks = {70,50,30,1,2,3,4,5,6,7,8,8}
print(marks,"\t", len(marks),type(marks))

for i in marks:
    print(i)


# Sets do not maintain a guaranteed positional order. You should not rely on the order in which elements are displayed.

#You cannot access a set using an index. Because sets are unordered, there is no concept of s[0], s[1], etc.

# print(marks[0])
# marks[0] = 50


# You can add or remove elements from a set after creating it  i.e. it is MUTABLE.
marks.add(90)
print(marks)
marks.remove(70)
print(marks)
marks.add("soumadeep")   # So a set can contain different type of datatypes.
print(marks)


# You can easily check whether an element exists or not.
print(20 in marks)
print("soumadeep" in marks)


# Supports Set Operations which List and Tuple does not supports.

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # this means union or OR.
print(a & b)  # this means intersection or AND.
print(a - b)    # Elements present in the first set but not the second.
print(b - a)
print(a ^ b)   #Symmetric Difference is ^ . Elements present in either set, but not in both.


s = set()     # an empty set is created like this. Because s= {} creates an empty dictionary, not an empty set.
print(s)
for i in s:
    print(i)

marks.clear()
print(marks)