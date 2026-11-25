galera = []
dados = []
maispesados = []
menospesados = []
pma = 0
pme = 99999
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    galera.append(dados[:])
    dados.clear()
    while True:
        continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
        if continuar in 'SN':
            break
    if continuar == 'N':
        break
for p in galera:
    if p[1] > pma:
        maispesados.clear()
        maispesados.append(p[0])
        pma = p[1]
    elif p[1] == pma:
        maispesados.append(p[0])
    if p[1] < pme:
        menospesados.clear()
        menospesados.append(p[0])
        pme = p[1]
    elif p[1] == pme:
        menospesados.append(p[0])
print('-=' * 30)
print(f'Ao todo, você cadastrou {len(galera)} pessoas.')
print(f'O maior peso foi de {pma} kg. Peso de {maispesados}.')
print(f'O menor peso foi de {pme} kg. Peso de {menospesados}.')
