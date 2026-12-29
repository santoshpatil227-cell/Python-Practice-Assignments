def main():
    def count_even(numbers):
        result = list(filter(lambda x: x % 2 == 0,numbers))
        return len(result)

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print(count_even(numbers))


if __name__ == "__main__":
    main()