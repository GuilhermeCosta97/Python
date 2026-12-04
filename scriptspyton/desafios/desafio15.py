nome = str(input('Digite o seu nome completo: '))
print(nome.upper())
print(nome.lower())
nome_limpo = nome.strip()
print(len(nome_limpo))
nome_limpo_semes = nome_limpo.replace(' ', '')
print(len(nome_limpo_semes))
palavra_nova = nome_limpo.split() [0]
print('O total de letras da primeira palavra do seu nome é: {}'.format(len(palavra_nova))) 