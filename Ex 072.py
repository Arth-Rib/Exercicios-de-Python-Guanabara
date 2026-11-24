i = ('zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez',
     'onze','doze','treze','catorze','quinze','dezesseis','dezessete','dezoito','dezenove','vinte')
while True:
    while True:
        n = int(input('Digite um numero entre 0 e 20: '))
        if 0 <= n <= 20:
            break
        print('Tente novamente.', end=' ')

    print(f'O numero digitado é o {i[n]}')
    c = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if c == 'N':
        break