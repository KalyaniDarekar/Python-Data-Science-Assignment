def chkGreater(Value1,Value2):
    if Value1 > Value2:
        return True
    else:
        return False
     
def main():
   
   NO1 = int(input("Enter first number: "))
   NO2 = int(input("Enter second number: "))
   Ans = chkGreater(NO1,NO2)
   if Ans==True:
       print(NO1,"is Greater")
   else:
       print(NO2,"is greater")
       Ans = chkGreater(NO1,NO2)
    

if __name__ == "__main__":
    main()

      
    
    
