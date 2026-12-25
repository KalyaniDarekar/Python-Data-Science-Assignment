def Grade(No):
    if(No >= 75 and No <= 100):
        print("Distinction")
    elif(No >=60 and No < 75):
        print("First Class")
    elif(No >=50 and No <60):
        print("Second class")
    elif(No > 1 and No < 50):
        print("fail")
    else:
        print("invalide Grade")

def main():
    Value = int(input("enter Grade: "))
    Grade(Value)

if __name__ == "__main__":
    main()