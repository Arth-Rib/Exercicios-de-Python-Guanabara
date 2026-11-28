import random
import time
from operator import itemgetter
jogadas = {}
for c in range(1, 5):
    jogadas[f'jogador {c}'] = random.randint(1, 6)
    print(f'O jogador {c} tirou: {jogadas[f'jogador {c}']}')
    time.sleep(1)
ranking = sorted(jogadas.items(), key=itemgetter(1), reverse=True)
print('-=' * 20)
print('Ranking dos jogadores'.center(20))
print('-=' * 20)
for j, p in enumerate(ranking):
    print(f'{j+1}º lugar {p[0]} tirou: {p[1]}'. center(20))
    time.sleep(1)
