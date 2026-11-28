import datetime
dados = dict()
dados['nome'] = str(input('Nome: '))
nasc = int(input('Ano de nascimento: '))
dados['idade'] = datetime.date.today().year - nasc
dados['ctps'] = int(input('Carteira de Trabalho (0 não tem): '))
if dados['ctps'] != 0:
    dados['contratação'] = int(input('Qual foi o ano de contratação?'))
    dados['salário'] = float(input('Qual o salário? R$'))
print(f'Nome: {dados["nome"]}')
print(f'Idade: {dados["idade"]}')
print(f'CTPS: {dados["ctps"]}')
if dados['ctps'] != 0:
    print(f'Contratado em: {dados['contratação']}')
    print(f'Salário: {dados["salário"]}')
    ap = 35 - (datetime.date.today().year - dados['contratação']) + dados['idade']
    print(f'Aposentadoria: {ap}')