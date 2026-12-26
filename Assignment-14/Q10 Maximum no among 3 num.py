MaxNo = lambda a,b,c : max(a,b,c)

def main():

    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    c = int(input("Enter a number: "))

    Ans = MaxNo(a,b,c)

    print("Maximum number is:", Ans)

if __name__ == "__main__":
    main()