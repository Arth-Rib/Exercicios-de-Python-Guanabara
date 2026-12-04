from time import sleep
def contador(i, f, p):
    if p == 0:
        p = 1
    print('-' * 30)
    print(f'Contagem de {i} até {f} de {abs(p)} em {abs(p)}.')
    if f > i:
        for c in range(i, f+1, p):
            print(c, end=' ')
            sleep(0.5)
    if f < i:
        for c in range(i, f-1, -(abs(p))):
            print(c, end=' ')
            sleep(0.5)
    print('FIM!')
    print('-' * 30)


contador(1, 10, 1)
contador(10, 0, 2)
while True:
    print('Agora é sua vez de personalizar a contagem!')
    i = int(input('Inicio: '))
    f = int(input('Fim: '))
    p = int(input('Passo: '))
    contador(i,f,p)
    sleep(0.5)
    while True:
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if continuar not in 'SN':
            print('Escolha uma das opções validas!')
        elif continuar in 'SN':
            break
    if continuar == 'N':
        break
print('FIM DO PROGRAMA!')