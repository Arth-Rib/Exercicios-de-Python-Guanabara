lista = []
while True:
    lista.append(int(input('Digite um valor: ')))
    while True:
        continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
        if continuar in 'SN':
            break
    if continuar in 'N':
            break
print('-=' * 30)
print(f'Você digitou {len(lista)} elementos.')
lista.sort(reverse=True)
print(f'Os valores em ordem decrescente são {lista}')
if 5 in lista:
    print(f'O valor 5 aparece na lista! Nas posições ', end=' ')
    for c , v in enumerate(lista):
        if v == 5:
            print(f'[{c}]', end=' ')
else:
    print(f'O valor 5 não aparece na lista!')