# Titulo, autor, ano da publicação, genero e numero de paginas
livros = []

for i in range(10):
    print(f'\n--- Livro {i+1} ---')

    livro = {}
    livro['Titulo'] = input('Digite o nome do livro: ')
    livro['Autor'] = input('Digite o nome do autor do livro: ')
    livro['Ano'] = int(input('Digite o ano de publicação livro: '))
    livro['Genero'] = input('Digite o gênero do livro: ')
    livro['Numero de Paginas'] = int(input('Digite a quantidade de páginas do livro: '))

    livros.append(livro)
    print('Livro cadastrado com sucesso!!! ')


print('\nMostrandos os livros com o ano de publicação a partir ou igual a 2020 ')
for l in livros:
    if l['Ano'] >= 2020:
        #print(l)
        print(f'Nome do livro: {l['Titulo']}')
        print(f'Ano do livro: {l['Ano']}')