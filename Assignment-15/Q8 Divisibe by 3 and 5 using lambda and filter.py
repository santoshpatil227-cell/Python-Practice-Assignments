def main():

    Data = [10, 15, 22, 25, 27, 45, 67, 80, 56, 35, 96]

    result = list(filter(lambda x : x%3==0 and x%5==0, Data))

    print(result)


if __name__ == "__main__":
    main()