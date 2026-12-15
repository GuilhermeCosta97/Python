name = str(input('Digite seu nome e sobrenome: ')).strip().split()
print(''.join(name))
print('Seu primeiro nome é: {}'.format(name [0]))
print('Seu ultimo nome é: {}'.format(name [-1]))