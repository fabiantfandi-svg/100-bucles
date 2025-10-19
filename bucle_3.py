def run():
    nums = list(range(8))
    Torres = []
    for n in nums:
        if n % 2 == 0:
            Torres.append(n)
    print(Torres)

if __name__ == "__main__":
    run()