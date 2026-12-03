largura = float(input('Qual a largura da parede ?: '))
altura = float(input('Qual a altura da parede ?: '))
print('A dimensao da parede é de {:.2f}X{:.2f} e sua area é de {:.3f}M2'.format(largura, altura, largura * altura))
print('Para pintar esta parede voce precisara de {:.2f}Lts de tinta'.format((largura * altura) / 2))