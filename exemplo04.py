# Dicionario - é com chaves
pessoa_vazio = {}
print(pessoa_vazio)

pessoa = {}
pessoa['Nome'] = 'Sabrina'
pessoa['Idade'] = 26
pessoa['Cidade'] = 'Niterói'
print(pessoa)

# Printa o que tem na chave cidade
print(pessoa['Cidade']) 

# Alterando valor da chave
pessoa['Idade'] = 27
print(pessoa)

# Adicionando uma chave nova
pessoa['Profissao'] = 'Programador' # Não coloca acento na palavra da chave
print(pessoa)

# Deletando uma chave
del pessoa['Cidade'] # Aqui estou especificando a chave
print(pessoa)