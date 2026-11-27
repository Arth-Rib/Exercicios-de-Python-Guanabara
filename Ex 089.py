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
print('<<< VOLTE SEMPRE! >>>')
