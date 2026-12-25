def ReverseDigit(no):
    iCount = 0
    iDigit = 0
    iRev= 0

    
    if no < 0:
        no = -no
    while(no != 0):
        iDigit = no % 10
        iRev = (iRev * 10) + iDigit
        no = no //10
    return iRev
   
                          
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = ReverseDigit(NO)
   print(Ans)
  
if __name__ == "__main__":
    main()

      
    
    
