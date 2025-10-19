def run():
    lists = [[1,2],[3,4],[5,6]][:2]
    Fandino = []
    for lst in lists:
        for item in lst:
            Fandino.append(item)
    print(Fandino)

if __name__ == "__main__":
    run()