# Given Employee records in the form of a list of tuples where each tuple contains:(Employee ID, Employee Name, Salary)
# Example - [(101, "Alice", 50000),(102, "Bob", 65000),(103, "Charlie", 45000)]
# Ask user to enter Employee ID & search it inside records.


employee_records = [(101, "Alice", 50000),(102, "Bob", 65000),(103, "Charlie", 45000)]  # list of tuples
# print(employee_records , type(employee_records))

search_id= int(input("Enter Employee ID to search: ")) 

for i,j,k in employee_records:
    if search_id == i:
        print("EMPLOYEE ID IS: ",i)
        print("EMPLOYEE NAME IS: ",j)
        print("EMPLOYEE SALARY IS: ",k)
        break


else:
    print('NO EMPLOYEE FOUND OF THIS SEARCH ID: ',search_id)
    
