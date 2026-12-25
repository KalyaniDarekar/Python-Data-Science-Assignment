def Factor(no):
    if no < 0:
        no = -no
    for i in range(1,no+1):
        if (no % i) == 0:
            print(i)
                          
def main():
   
   NO = int(input("Enter number: "))
  
   Ans = Factor(NO)
  
  
if __name__ == "__main__":
    main()

      
    
    
