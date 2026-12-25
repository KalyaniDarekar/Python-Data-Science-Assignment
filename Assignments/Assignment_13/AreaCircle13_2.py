def AreaCircle(No,Pi = 3.14):
    Area = No*No*Pi
    return Area 

def main():
    radius = int(input("Enter radius :"))
    result = AreaCircle(radius)
    print(result)

if __name__ == "__main__":
    main()

