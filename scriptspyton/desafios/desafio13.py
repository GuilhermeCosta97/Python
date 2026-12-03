from math import hypot
co = float(input('Digite o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))
hip = hypot(co, ca)
print ('O vaalor da hipotenusa é {:.2f}'.format(hip))