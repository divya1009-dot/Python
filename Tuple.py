def pali(r):
    e=len(r)-1
    b=0
    while b<e:
        if r[b]!=r[e]:
            return False
        e=e-1
        b=b+1
    return True
tuple=(2, 3, 4, 4, 3, 2)
if pali(tuple):
    print('it is a flip flop')
else:
    print("it is not a flip-flop")