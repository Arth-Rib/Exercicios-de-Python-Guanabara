palavras = ('aprender','programar', 'linguagem','python','curso','gratis', 'estudar', 'praticar','trabalhar','mercado','programador','futuro')
for p in palavras:
    print(f'\nNa palavra {p} temos ', end='')
    c = p.lower()
    for letra in c:
        if letra in 'aeiou':
            print(letra, end=' ')
