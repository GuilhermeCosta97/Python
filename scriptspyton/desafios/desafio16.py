numero = str(input('Digite um numero de 0 a 9999: '))
texto = ('000' + numero) [-4:]
print('Unidade: {}'.format(texto[3]))
print('Dezena: {}'.format(texto[2]))
print('Centena: {}'.format(texto[1]))
print('Milhar: {}'.format(texto[0]))