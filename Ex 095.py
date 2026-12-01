stats = {}
dados = []
while True:
    stats['nome'] = str(input('Nome do jogador: ')).capitalize().strip()
    partidas = int(input(f'Quantas partidas {stats["nome"]}: '))
    stats['gols'] = list()
    for c in range(0, partidas):
        stats['gols'].append(int(input(f'Quantos gols na partida {c+1}: ')))
    stats['total'] = sum(stats['gols'])
    dados.append(stats.copy())
    stats.clear()
    continuar = str(input('Quer continuar? [S/N] ')).upper()
    if continuar == 'N':
        break
print('-='*30)
print('cod '.center(5), end=' ')
print('nome'. center(10), end=' ')
print('gols'.center(20), end=' ')
print('total'.center(5))
for c in dados:
    print(f'{dados[c]}'.center(5), end=' ')
    print(f'{dados[c]["nome"]}'.center(10), end=' ')
    print(f'{dados[c]["gols"]}'.center(20), end=' ')
    print(f'{dados[c]["total"]}'.center(5))
while True:
    md = int(input('Deseja mostrar dados de qual jogador? '))
    if md not in range(0,len(dados)+1):
        print(f'ERRO! Não existe jogador com o codigo {md}! Tente novamente.')
    elif md == 999:
        break
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {dados[md]["nome"]} --')
        for c in dados[md]["gols"]:
            print(f'No jogo {c} fez {dados[md]["total"][c]} gols')

