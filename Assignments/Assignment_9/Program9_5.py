def chkdivisible(Value):
   if((Value%3==0) and (Value%5==0)):
      return True
   else:
      return False
     
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = chkdivisible(NO)
   if Ans == True:
      print("Divisible by 3 and 5")
   else:
      print("Not Divisible by 3 and 5")
      
 
if __name__ == "__main__":
    main()

      
    
    
