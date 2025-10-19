def run():
    keys = ['k1','k2','k3'][:2]
    vals = list(range(4))
    Fandino = {}
    for k, val in zip(keys, vals):
        Fandino[k] = val
    print(Fandino)

if __name__ == "__main__":
    run()