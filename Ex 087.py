matriz = [[], [], []]
pos1 = pos2 = pos3 = 0
pares = 0
ms = []
for c in range(0, 9):
    if c < 3:
        matriz[0].append(int(input(f'Digite um valor para [0 , {pos1}]: ')))
        pos1 += 1
    elif c < 6:
        matriz[1].append(int(input(f'Digite um valor para [1 , {pos2}]: ')))
        pos2 += 1
    elif c > 5:
        matriz[2].append(int(input(f'Digite um valor para [2 , {pos3}]: ')))
        pos3 += 1
for i in matriz[0]:
    if i % 2 == 0:
        pares += i
for i in matriz[1]:
    if i % 2 == 0:
        pares += i
for i in matriz[2]:
    if i % 2 == 0:
        pares += i
ms.append(matriz[1][0])
ms.append(matriz[1][1])
ms.append(matriz[1][2])
tc = matriz[0][2] + matriz[1][2] + matriz[2][2]
print('-='*40)
print(f'[ {matriz[0][0]} ] [ {matriz[0][1]} ] [ {matriz[0][2]} ]')
print(f'[ {matriz[1][0]} ] [ {matriz[1][1]} ] [ {matriz[1][2]} ]')
print(f'[ {matriz[2][0]} ] [ {matriz[2][1]} ] [ {matriz[2][2]} ]')
print('-='*40)
print(f'A soma de todos os valores pares digitados é {pares}.')
print(f'A soma dos valores da terceira coluna é {tc}.')
print(f'O maior valor da segunda linha é {max(ms)}.')
