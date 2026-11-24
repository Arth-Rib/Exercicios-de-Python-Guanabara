import random
#ns = tuple(random.sample(range(0,10),5)) minha solução
ns = (random.randint(1, 10), random.randint(1, 10), random.randint(1, 10),
      random.randint(1, 10), random.randint(1, 10))
print(f'Os valores sorteados foram: {ns}')
print(f'O menor valor sorteado foi {min(ns)}')
print(f'O maior valor sorteado foi {max(ns)}')
