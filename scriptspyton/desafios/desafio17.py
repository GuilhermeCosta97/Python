cidade = str(input('Digite o nome da sua cidade: ')).strip().upper() [:5]
print('O nome da cidade começa com Santo?  {}'.format(cidade[:5] == 'SANTO'))