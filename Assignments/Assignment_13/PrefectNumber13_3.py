def prefectNumber(No):
    sum = 0
    for i in range(1,No, 1):
        if(No % i == 0):
            sum = sum + i
    if(sum == No):
        return True
    else:
        return False

def main():
    value = int(input("enter Number : "))
    result = prefectNumber(value)

    if(result == True):
        print("Number is Perfect")
    else:
        print("Number is not perfect")

if __name__ == "__main__":
    main()
