# Create empty dictionary
users = {}

# number of users
n = int(input("Enter number of users: "))

# user details and store in dictionary
for i in range(n):
    user_id = input("Enter User ID: ")
    name = input("Enter User Name: ")
    age = int(input("Enter User Age: "))
    
    # Store details in dictionary
    users[user_id] = {"Name": name, "Age": age}

print("\n Data of Users:", users)

# Search by user id
search_id = input("\nEnter User ID to search details: ")

#printing Details

if search_id in users:
    print("User Details:")
    print("ID:", search_id)
    print("Name:", users[search_id]["Name"])
    print("Age:", users[search_id]["Age"])
else:
    print("User not found!")