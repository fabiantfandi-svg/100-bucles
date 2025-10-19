def run():
    a = list(range(5))
    b = [n+10 for n in a]
    Torres = []
    for x, y in zip(a, b):
        Torres.append(x + y)
    print(Torres)

if __name__ == "__main__":
    run()