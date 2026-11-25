lista = []
for c in range(0, 5):
    lista.append(int(input(f'Digite um valor da posição {c.__index__()}: ')))
print(f'Você digitou os valores {lista}')
print(f'O maior valor digitado foi {max(lista)} nas posições ', end='')
for c, v in enumerate(lista):
    if v == max(lista):
        print(f'{c}', end=' - ')
print(f'\nO menor valor digitado foi {min(lista)} nas posições ', end='')
for c, v in enumerate(lista):
    if v == min(lista):
        print(f'{c}', end=' - ')