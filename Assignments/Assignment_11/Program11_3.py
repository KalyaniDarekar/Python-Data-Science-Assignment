def CountDigit(no):
    iCount = 0
    iDigit = 0
    iSum= 0
    
    if no == -no:
        no = -no
    while(no != 0):
        iDigit = no % 10
        iCount = iCount + 1
        iSum = iSum + iCount
        no = no //10
    return iSum    
         
                     
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = CountDigit(NO)
   print(Ans)
if __name__ == "__main__":
    main()

      
    
    
