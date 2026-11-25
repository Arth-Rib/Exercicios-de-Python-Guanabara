lista = []
pares = []
impares = []
while True:
    lista.append(int(input('Digite um valor: ')))
    while True:
        continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
        if continuar in 'SN':
            break
    if continuar == 'N':
        break
for c in lista:
    if c % 2 == 0:
        pares.append(c)
    else:
        impares.append(c)
print(f'A lista completa é {lista}')
print(f'A lista com pares é {pares}')
print(f'A lista com ímpares é {impares}')