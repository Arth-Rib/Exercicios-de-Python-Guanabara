from time import sleep
def maior(lst):
    tam = len(lst)
    print('-='*30)
    print('Analisando os valores passados...')
    for c in range(0,tam):
        print(f'{lst[c]}', end=' ')
        sleep(0.5)
    print(f'Foram informados {len(lst)} valores ao todo.')
    if tam > 0:
        print(f'O maior valor informado foi {max(lst)}.')
    elif tam == 0:
        print(f'O maior valor informado foi {len(lst)}.')
    sleep(0.5)

valores = [2,9,4,5,7,1]
maior(valores)
valores = [4,7,0]
maior(valores)
valores = [1,2]
maior(valores)
valores = [6]
maior(valores)
valores = []
maior(valores)