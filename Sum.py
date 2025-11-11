class sum :
    def greater(self,a,b):
       self.a = a
       self.b = b 
       if(self.a> self.b):
          print("A is greater")
       else:
          print("B is greater")

ob = sum()
ob.greater(3,4)