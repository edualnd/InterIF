def j():
    nCompetidor = int(input())
    nSaltos = int(input())
    saltos = {}
    for i in range(nCompetidor):
        nomeCompetidor = input()
        saltosComp = []
        for j in range(nSaltos):
            salto = list(input().split())
            if len(salto)==1:
                saltosComp.append(float(salto[0]))
        saltos.update({nomeCompetidor:saltosComp})

    maior = 0
    nomeGanhador = ""
    for c, v in saltos.items():
        for i in v:
            if i > maior:
                maior = i
                nomeGanhador = c
    return "\n".join([nomeGanhador, str(maior)])

print(j())