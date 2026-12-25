def ChkVowel(char):
    if(char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u' ):
        return True 
    else:
        return False

def main():
    Char = (input("Enter charcter: "))
    Result = ChkVowel(Char)

    if(Result == True):
        print("It is Vowel")
    else:
        print("It is not Vowel")

if __name__ == "__main__":
    main()
