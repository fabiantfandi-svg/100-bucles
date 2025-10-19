def run():
    arr = [1,2,2,3,1,2][:5]
    Fabian = {}
    for n in arr:
        if n in Fabian:
            Fabian[n] += 1
        else:
            Fabian[n] = 1
    print(Fabian)

if __name__ == "__main__":
    run()