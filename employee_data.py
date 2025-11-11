employees = {}

while True:
    print("\n1.Add  2.Delete  3.Update  4.Show  5.Search  6.Exit")
    ch = input("Enter choice: ")
    if ch == '1':
        i = input("Enter ID: ")
        n = input("Enter Name: ")
        a = input("Enter Age: ")
        s = input("Enter Salary: ")
        employees[i] = {"Name": n, "Age": a, "Salary": s}
        print("Employee Added!")
    elif ch == '2':
        i = input("Enter ID to delete: ")
        if i in employees:
            del employees[i]
            print("Deleted!")
        else:
            print("Employee not found!")

    elif ch == '3':
        i = input("Enter ID to update name: ")
        if i in employees:
            new_name = input("Enter new name: ")
            employees[i]["Name"] = new_name
            print("Updated!")
        else:
            print("Employee not found!")

    elif ch == '4':
        if employees == {}:
            print("No employees!")
        else:
            for i in employees:
                print("ID:", i, "Name:", employees[i]["Name"], "Age:", employees[i]["Age"], "Salary:", employees[i]["Salary"])

    elif ch == '5':
        i = input("Enter ID to search: ")
        if i in employees:
            print("ID:", i, "Name:", employees[i]["Name"], "Age:", employees[i]["Age"], "Salary:", employees[i]["Salary"])
        else:
            print("Employee not found!")

    elif ch == '6':
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
