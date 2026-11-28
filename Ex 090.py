aluno = {}
aluno['Nome'] = str(input('Nome do aluno: '))
aluno['Média'] = float(input(f'Média de {aluno["Nome"]}: '))
print(f'O nome é {aluno["Nome"]}.')
print(f'A média é igual a {aluno["Média"]}')
if aluno["Média"] < 7:
    print('Situação é igual a REPROVADO!')
elif aluno["Média"] >= 7:
    print('Situação é igual a APROVADO!')