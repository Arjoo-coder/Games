# Creating Empty Dictionary
users = {}

# Input number of Users
n = int(input("Enter number of Users: "))

# Getting Details
for i in range(n):

    user_id = int(input("Enter ID : "))
    user_name = input("Enter User Name : ")
    user_age = int(input("Enter age : "))
    user_sal = float(input("Enter Salary : "))

    users[user_id] = {"Name": user_name, "Age ": user_age, "Salary" : user_sal}

# Getting Search ID
search_id = int(input("Enter User ID you want to search : "))

# Showing Information 
if search_id in users :
    print(f"User ID: {search_id}")
    print("Name:", users[search_id][user_name])
    print("Age:", users[search_id][user_age])
    print("Salary:", users[search_id][user_sal])

else:
    print("User not found.")



