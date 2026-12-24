def Sum(num):
   iFact = 1
   i = 1
   
   while (i <= num):
      iFact = iFact * i
      i = i + 1
   return iFact
                 
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = Sum(NO)
   print(Ans)
 
if __name__ == "__main__":
    main()

      
    
   