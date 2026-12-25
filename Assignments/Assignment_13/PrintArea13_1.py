def printArea(No1 , No2):
    return No1 *No2 

def main():
    Length = int(input("Enter Length: "))
    width = int(input("Enter width: "))
    result = printArea(Length ,width)
    print("Area is : ",result)

if __name__ == "__main__":
    main()