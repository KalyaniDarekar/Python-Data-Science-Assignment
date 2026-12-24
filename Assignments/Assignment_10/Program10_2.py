def Sum(num):
   i = 0
   sum = 0
   while (i <= num):
      sum = sum + i
      i = i + 1
   return sum
                 
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = Sum(NO)
   print(Ans)
 
if __name__ == "__main__":
    main()

      
    
   