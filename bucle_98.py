def run():
    s = "abracadabra"[:11]
    David = {}
    for ch in s:
        David[ch] = David.get(ch, 0) + 1
    print(David)

if __name__ == "__main__":
    run()