lista = []
dados = {}
c = sm = 0
while True:
    dados['nome'] = str(input('Nome: ')).capitalize()
    dados['idade'] = int(input('Idade: '))
    dados['sexo'] = str(input('Sexo [M/F]: ')).upper()
    c += 1
    sm += dados['idade']
    lista.append(dados.copy())
    dados.clear()
    while True:
        continuar = str(input('Continuar? [S/N]')).upper()
        if continuar in 'SN':
            break
    if continuar == 'N':
        break
md = sm/c
print('-='*30)
print(f'- O gurpo tem {len(lista)} pessoas.')
print(f'- A média de idade é de {md} anos.')
print('- As mulheres cadastradas foram:', end=' ')
for c in range(0, len(lista)):
    if lista[c]['sexo'] == 'F':
        print(f'{lista[c]["nome"]} |', end=' ')
print('\n- Lista de pessoas que estão acima da média de idade:')
for c in range(0, len(lista)):
    if lista[c]['idade'] > md:
        print(f'* nome = {lista[c]['nome']}, idade = {lista[c]['idade']}, sexo = {lista[c]['sexo']}')
print('<<ENCERRADO>>')