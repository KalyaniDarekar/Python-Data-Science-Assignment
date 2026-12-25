def Add(No1 , No2):
    return No1 +No2 
def Sub(No1 , No2):
    return No1 - No2 
def Mult(No1,No2):
    return No1 * No2
def Div(No1 ,No2):
    return No1 / No2

def main():
    value1 = int(input("Enter First Number: "))
    value2 = int(input("Enter Second Number:"))

    result = Add(value1 , value2)
    print(result)

    result = Sub(value1 , value2)
    print(result)

    result = Mult(value1 , value2)
    print(result)

    result = Div(value1 , value2)
    print(result)

if __name__ == "__main__":
    main()