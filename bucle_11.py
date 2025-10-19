def run():
    Torres = [1,2,3,4,5][:2]
    for n in Torres[:]:
        if n % 2 == 0:
            Torres.remove(n)
    print(Torres)

if __name__ == "__main__":
    run()