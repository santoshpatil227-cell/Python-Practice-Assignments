def main():

    no = input("Enter the number: ")

    rev = no[::-1]

    if no == rev:
        print("Yes")
    else:
        print("No")



if __name__ == "__main__":
    main()