stats = {'nome':'a','gols':[]}
stats['nome'] = str(input('Nome do jogador: '))
partidas = int(input(f'Quantas partidas {stats["nome"]}: '))
for c in range(0, partidas):
    stats['gols'].append(int(input(f'Quantos gols na partida {c+1}: ')))
stats['total'] = sum(stats['gols'])
print(f'O jogador {stats['nome']} jogou {partidas} partidas.')
for c in range(0, partidas):
    print(f'=> Na partida {c+1}, fez {stats["gols"][c]} gols. ')