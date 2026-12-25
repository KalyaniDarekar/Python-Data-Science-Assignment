def CountDigit(no):
    iCount = 0
    iDigit = 0
    iSum= 0
    
    if no == -no:
        no = -no
    while(no != 0):
        iDigit = no % 10
        iCount = iCount + 1
        no = no //10
    return iCount    
         
                     
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = CountDigit(NO)
   print(Ans)
if __name__ == "__main__":
    main()

      
    
    
