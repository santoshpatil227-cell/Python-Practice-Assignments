ChkOdd = lambda No: No % 2 == 1  

def main():

    No = int(input("Enter a number: "))

    if ChkOdd(No):
        print("True")
    else:
        print("False")


if __name__ == "__main__":
    main()