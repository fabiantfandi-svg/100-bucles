def run():
    Torres = {'a':1,'b':2,'c':3}
    for k in list(Torres.keys()):
        Torres[k] = Torres[k] * (3)
    print(Torres)

if __name__ == "__main__":
    run()