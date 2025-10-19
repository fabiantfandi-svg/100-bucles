def run():
    arr = list(range(14))
    Torres = []
    k = 3
    for i in range(len(arr) - k + 1):
        s = 0
        for j in range(i, i+k):
            s += arr[j]
        Torres.append(s)
    print(Torres)

if __name__ == "__main__":
    run()