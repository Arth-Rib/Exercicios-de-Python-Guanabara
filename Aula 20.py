'''def soma(a, b):
    print(f'A = {a} e B = {b}')
    s = a + b
    print(f'A soma de A + B é {s}.')


soma(1, 2)
soma(7, 8)'''

'''def contador(*num):
    tam = len(num)
    print(f'Recebi os valore {num} e ao todo são {tam} números.')


contador(8, 1, 7)
contador(8,0)
contador(4, 4, 7,6,2)'''
def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1


valores = [6,3,9,1,0,2]
dobra(valores)
print(valores)