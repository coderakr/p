step = 0
def iter(n):
    global step

    a, b = 0,1
    for i in range(n):
        print(a, end=" ")
        a , b = b, a+b
        step += 1
    return step

s = iter(5)
print("\nstep ", s)

