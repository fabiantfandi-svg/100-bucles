def run():
    nums = list(range(14))
    evens = []
    odds = []
    for n in nums:
        if n % 2 == 0:
            evens.append(n)
        else:
            odds.append(n)
    Fabian = (evens, odds)
    print(Fabian)

if __name__ == "__main__":
    run()