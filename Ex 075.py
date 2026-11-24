num = (int(input('Digite um valor: ')), int(input('Digite um valor: ')),
       int(input('Digite um valor: ')), int(input('Digite um valor: ')))
print(f'Os valores digitados foram: {num}')
print(f'O valor 9 apareceu {num.count(9)} vezes')
if 3 in num:
    print(f'O valor 3 apareceu na {num.index(3)+1}ª posição')
else:
    print('O valor 3 apareceu em nenhuma posição.')
print(f'Os valores pares digitados foram:', end=' ')
for n in num:
    if n % 2 == 0:
        print(n, end=' ')







# Minha solução
'''p = int(input('Digite um valor: '))
s = int(input('Digite um valor: '))
t = int(input('Digite um valor: '))
q = int(input('Digite um valor: '))
u = (p,s,t,q)
print(f'O numero 9 apareceu {u.count(9)} vezes')
if 3 in u:
    print(f'O valor 3 apareceu na {u.index(3)+1}ª posição.')
else:
    print(f'O valor 3 apareceu em nenhuma posição.')
print(f'Os valores pares digitados foram:', end=' ')
for n in u:
    if n % 2 == 0:
        print(n, end=' ')'''