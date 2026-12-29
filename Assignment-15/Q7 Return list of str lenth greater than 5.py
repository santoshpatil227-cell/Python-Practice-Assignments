def main():

    Data = ["Apple", "Banana", "Hello", "Welcome", "Why", "Hi", "Orange", "Umbrella", "Bye"]

    result = list(filter(lambda x : len(x)>5, Data))

    print(result)


if __name__ == "__main__":
    main()