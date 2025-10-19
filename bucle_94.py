def run():
    lst = list(range(5))
    temp = []
    for x in lst:
        temp.append(x*2)
    David = tuple(temp)
    print(David)

if __name__ == "__main__":
    run()