def run():
    items = ['x','y','z','w'][:3]
    David = []
    for idx, it in enumerate(items, 1):
        David.append((idx, it))
    print(David)

if __name__ == "__main__":
    run()