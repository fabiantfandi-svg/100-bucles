def run():
    a = {'x':1,'y':2}
    b = {'y':3,'z':4}
    Fandino = a.copy()
    for k, val in b.items():
        Fandino[k] = Fandino.get(k, 0) + val
    print(Fandino)

if __name__ == "__main__":
    run()