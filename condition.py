age=18
if(age >= 18):
    status = "ADULT"
else:
    status = "MINOR"
print(status)

marks=85
if(marks<=30 and marks>=0):
    result="Fail !!"
elif(marks>=31 and marks<=50):
    result="C Grade"
elif(marks>=51 and marks<=90):
    result="B Grade"
elif(marks>=91 and marks<=100):
    result="A Grade"
else:
    result="Can't Say~~"

print(f"According to Your marks : {marks}, You are in {result}")

n= -9
if(n>0):
    if(n%2==0):
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
else:
    if(n%2==0):
        print("Negative Even Number")
    else:
        print("Negative Odd Number")

age=12
eligible= "Adult " if age>=18 else "Minor"
print(eligible)