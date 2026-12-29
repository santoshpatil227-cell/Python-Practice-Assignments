from functools import reduce

def main():

    Data = [1,2,4,24,3,7,-6,9,8]

    result = reduce(lambda a, b: min(a, b), Data)

    print(result)

if __name__ == "__main__":
    main()