def area(largura, comprimento):
    ar = largura * comprimento
    print(f'A área do terreno {largura} x {comprimento} é de {ar}m².')
def lin():
    print('-' * 30)

print('CONTROLE DE TERRENOS'.center(30))
lin()
largura = float(input('Largura do terreno (m): '))
comprimento = float(input('Comprimento do terreno (m): '))
area(largura, comprimento)

