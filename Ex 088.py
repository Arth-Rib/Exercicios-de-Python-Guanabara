import random
import time
print('-'*40)
print('JOGUE NA MEGA SENA'.center(40))
print('-'*40)
N = int(input('Quantos jogos deseja jogar? '))
lista = []
print(f"{f' Sorteando {N} jogos ':=^30}")
for c in range(0, N):
    lista.append(random.sample(range(1,61), 6))
for c in range(0, N):
    time.sleep(0.5)
    lista[c].sort()
    print(f'Jogo {c+1}: {lista[c]}')
time.sleep(1)
print('< BOA SORTE >'.center(30,'='))
