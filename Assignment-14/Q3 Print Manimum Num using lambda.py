MaxNo = lambda a, b : b if a > b else a

def main():

    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))

    Ans = MaxNo(a, b)

    print("Mininum number is:", Ans)

if __name__ == "__main__":
    main()