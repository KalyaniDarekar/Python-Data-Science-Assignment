def ChkPrime(no):
    iCnt = 0
    for i in range(1,no,1):
         if no % i ==0 :
             iCnt = iCnt + 1
    if (iCnt==1):
        return True
    else:
        return False
            
                     
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = ChkPrime(NO)
   if(Ans ==False):
       print("It is not prime")
   else:
       print("It is prime")
       

if __name__ == "__main__":
    main()

      
    
    
