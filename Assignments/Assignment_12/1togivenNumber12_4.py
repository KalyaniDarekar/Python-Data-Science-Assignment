def DisplayNumber(No):
    for i in range(1 ,No+1,1):
        print(i,end=" ")

def main():
    value = int(input("Enter Number: "))
    DisplayNumber(value)

if __name__ == "__main__":
    main()