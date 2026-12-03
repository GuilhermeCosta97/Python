km = float(input('Quantos KM foram percorridos ?: '))
dia = int(input('Quantos dias de aluguel ?: '))
res = (km * 0.15) + (dia * 60)
print ('O valor total do aluguel foi de: R${:.2f} reais'.format(res))