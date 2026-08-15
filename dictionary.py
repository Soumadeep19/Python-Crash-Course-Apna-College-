# Dictionary stores data in key-value pairs and inside { } braces like {key:value,key: value}
# Key cannot be duplicate but values can be duplicate.  
# Dictionary = Key-Value Pairs + Ordered + Mutable + Unique Keys + No Indexing

dict = {
    "name": "xyz",
    "age": 21,
    "branch": "ECE",
    "total_marks" : 97,
    "year": 4
}   

print(dict,"\t", type(dict), "\t", len(dict))   #Python dictionaries maintain insertion order.

dict["name"] = "Soumadeep"     # dictionary is mutable.
print(dict["name"]) 

dict["College"] = "Techno Main Salt Lake"    # add a new key value pair.
print(dict["College"])

for i in dict:
    print(i,"->", dict[i])

# print(dict[1])                # Dictionary does not supports indexing.


print("Soumadeep" in dict)    # Supports Membership Testing.
print("name" in dict)