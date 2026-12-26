MaxNo = lambda a, b : a if a > b else b

def main():

    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))

    Ans = MaxNo(a, b)

    print("Maximum number is:", Ans)

if __name__ == "__main__":
    main()