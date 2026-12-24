def main():

    no = float(input("Enter the marks: "))

    if no >= 75:
        print("Distinction")
    elif no >= 60:
        print("First Class")
    elif no >= 50:
        print("Second Class")
    elif no < 50:
        print("Fail")

if __name__ == "__main__":
    main()