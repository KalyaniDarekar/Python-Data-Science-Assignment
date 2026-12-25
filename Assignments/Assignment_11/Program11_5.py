def ChkPalindrome(no):
    iCount = 0
    iDigit = 0
    iRev= 0
    iValue = no
    
    if no < 0:
        no = -no
    while(no != 0):
        iDigit = no % 10
        iRev = (iRev * 10) + iDigit
        no = no //10
    
    if iRev == iValue:
        return True
    else:
        return False 
                          
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = ChkPalindrome(NO)
   print(Ans)
   if Ans == True:
       print("palindrome")
   else:
       print("not palindrome")
if __name__ == "__main__":
    main()

      
    
    
