

def b():
    n = int(input())
    lista = []
    for i in range(n):
        lista.append(list(map(int, input().split())))

    onde = list(map(int, input().split()))
    lista.append(lista[0])

    # Area Total
    m1 = []
    m2 = []
    for i in range(n):
        mult1 = lista[i][0] * lista[i+1][1]
        mult2 = lista[i][1] * lista[i+1][0]
        m1.append(mult1)
        m2.append(mult2)

    areaTotal = abs(sum(m1) - sum(m2)) * 1 / 2
    # Triangulos
    tri = []
    for i in range(n):
        temp = [onde, lista[i], lista[i+1], onde]
        m1 = []
        m2 = []

        for i in range(3):
            mult1 = temp[i][0] * temp[i + 1][1]
            mult2 = temp[i][1] * temp[i + 1][0]

            m1.append(mult1)
            m2.append(mult2)

        a = abs(sum(m1) - sum(m2)) * 1 / 2
        tri.append(a)


    if sum(tri) == areaTotal:
        return "DENTRO"
    else:
        return "FORA"

print(b())

"""
3 2 6 3 = 3 + 2 + 18 = 23
3 1 1 3 = 6 + 6 + 3 = 15 = 38 = 19

3 6 4 3
3 1 4 3

3 4 6 3
3 4 4 3

3 6 4 3
3 4 7 3

3 4 2 3
3 7 7 3

3 2 2 3
3 7 1 3




5
-4 0
5 0
-3 3
-1 -2
2 4
3 3
"""