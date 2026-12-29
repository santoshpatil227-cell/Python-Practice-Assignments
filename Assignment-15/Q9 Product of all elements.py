from functools import reduce

def main():

    def multiply(numbers):
        result = reduce(lambda a, b: a * b, numbers)
        return result

    numbers = [2, 3, 4, 5]

    print(multiply(numbers))

if __name__ == "__main__":
    main()