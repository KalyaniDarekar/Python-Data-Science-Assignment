def Even(num):
   i = 1
   while (i <= num):
      if (i % 2 == 1):
         print(i)
      i = i + 1
   
               
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = Even(NO)
   print(Ans)
 
if __name__ == "__main__":
    main()

      
    
   