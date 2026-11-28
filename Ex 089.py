'''Minha solução
import time
alunos = [[[]]]
mediac = []
while True:
    alunos.append(str(input('Nome: ')))
    alunos[0].append(float(input('Nota 1: ')))
    alunos[0][0].append(float(input('Nota 2: ')))
    continuar = str(input('Quer continuar? [S/N] ')).upper()
    if continuar == 'N':
        break
for c in range(len(alunos[0][0])):
    n1 = alunos[0][c+1]
    n2 = alunos[0][0][c]
    media = (n1+n2)/2
    mediac.append(media)
print('-='*30)
print('No.'.center(5,' '),end=' ')
print('Nome'.center(12,' '),end=' ')
print('Média'.center(5,' '))
print('-'*30)
for c in range(len(alunos[0][0])):
    print(f'{c}'.center(5,' '), end=' ')
    print(f'{alunos[c+1]}'.center(12,' '), end=' ')
    print(f'{mediac[c]}'.center(5,' '))
print('-' * 30)
while True:
    mn = int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if mn == 999:
        break
    print(f'As notas de {alunos[mn+1]} foram: ' , end=' ')
    print(f'{alunos[0][mn+1]} e', end=' ')
    print(f'{alunos[0][0][mn]}')
    print('-'*30)
print('FINALIZANDO...')
time.sleep(2)
print('<<< VOLTE SEMPRE! >>>')'''

#Solução do curso em video
ficha = list()
while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2)/2
    ficha.append([nome, [nota1, nota2], media])
    resp = str(input('Quer continuar? [S/N] ')).upper()
    if resp == 'N':
        break
print('-='*30)
print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-'*30)
for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')
while True:
    print('-'*30)
    opc = int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if opc == 999:
        print('FINALIZANDO...')
        break
    if opc <= len(ficha)-1:
        print(f'Notas de ficha {ficha[opc][0]} são {ficha[opc][1]}')
print('<<< VOLTE SEMPRE! >>>')
