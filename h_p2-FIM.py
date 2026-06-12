
def lenMaiorqUm(lista):
    for i in lista.values():
        if len(i)==1:
            return True
    return False
def h():
    n = int(input())
    rede = {}
    critico = 0
    for i in range(n):
        rede.update({int(input()): list(map(int, input().split()))})

    redesCompleta = {}
    for c, v in rede.items():
        redesCompleta.update({c: list(v)})
        for c1, v1 in rede.items():
            if c in v1 and c1 not in v:
                redesCompleta[c].append(c1)

    while lenMaiorqUm(redesCompleta):
        for c, v in redesCompleta.items():
            if len(v) == 1:
                critico += 1
                redesCompleta.pop(c)
                for c1, v1 in redesCompleta.items():
                    if c in v1:
                        redesCompleta[c1].remove(c)
                break


    return critico


print(h())