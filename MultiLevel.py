class base:
    print("Hello ")
    def __init__(self):
        print("Python")
    
class child(base):
    print("Get Ready!! ")
    def __init__(self):
        print("Programming")

class base2(child) :
    def __init__(self):
        print("Perform Coding")

c = child()
d = base2()