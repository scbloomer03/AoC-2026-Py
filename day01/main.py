from collections import Counter

def resolver(ruta):
    with open(ruta) as f:
        ids = [int(line) for line in f if line.strip()]


    conteo = {}
    for id in ids:
        conteo[id] = conteo.get(id,0) + 1
    conteo = sorted(conteo.items(),key=lambda x : -x[1])
    top3 = conteo[:3]

    resultado = 1
    for id_, veces in top3:
        resultado *= id_

    return resultado

def resolver2(ruta):
    with open(ruta) as f:
        ids = [int(line) for line in f if line.strip()]


    conteo = {}
    for id in ids:
        conteo[id] = conteo.get(id,0) + 1
    conteo = sorted(conteo.items(),key=lambda x : x[1])
    top3 = conteo[:3]

    resultado = 1
    for id_, veces in top3:
        resultado *= id_

    return resultado
print(resolver2("input.txt"))
