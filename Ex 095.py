stats = {}
dados = []
while True:
    stats['nome'] = str(input('Nome do jogador: ')).capitalize().strip()
    partidas = int(input(f'Quantas partidas {stats["nome"]} jogou? '))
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
    print(f'{dados.index(c)}'.center(5), end=' ')
    print(f'{c["nome"]}'.center(10), end=' ')
    print(f'{c["gols"]}'.center(20), end=' ')
    print(f'{c["total"]}'.center(5))
while True:
    md = int(input('Deseja mostrar dados de qual jogador? '))
    if md == 999:
        break
    elif md not in range(0,len(dados)+1):
        print(f'ERRO! Não existe jogador com o codigo {md}! Tente novamente.')
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {dados[md]["nome"]} --')
        for c, v in enumerate(dados[md]["gols"]):
            print(f'No jogo {c} fez {v} gols.'.center(20))

