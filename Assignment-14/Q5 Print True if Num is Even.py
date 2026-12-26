ChkEven = lambda No: No % 2 == 0  

def main():

    No = int(input("Enter a number: "))

    if ChkEven(No):
        print("True")
    else:
        print("False")


if __name__ == "__main__":
    main()