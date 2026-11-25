''' Minha solução
lista = []
for c in range(0, 5):
    n = int(input('Digite um valor: '))
    if lista == []:
        lista.append(n)
        print(f'Adicionado na posição {lista.index(n)}')
    elif n < lista[0]:
        lista.insert(0, n)
        print(f'Adicionado na posição {lista.index(n)}')
    elif len(lista) < 2 or n < lista[1]:
        lista.insert(1, n)
        print(f'Adicionado na posição {lista.index(n)}')
    elif len(lista) < 3 or n < lista[2]:
        lista.insert(2, n)
        print(f'Adicionado na posição {lista.index(n)}')
    elif len(lista) < 4 or n < lista[3]:
        lista.insert(3, n)
        print(f'Adicionado na posição {lista.index(n)}')
    elif len(lista) < 5 or n < lista[4]:
        lista.insert(4, n)
        print(f'Adicionado na posição {lista.index(n)}')
    else:
        lista.insert(5, n)
        print(f'Adicionado na posição {lista.index(n)}')
print(lista)'''

lista = []
for c in range(0, 5):
    n = int(input('Digite um valor: '))
    if c == 0 or n > lista[-1]:
        lista.append(n)
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                break
            pos += 1
print('-='*30)
print(f'Os valores digitados em ordem foram {lista}')
