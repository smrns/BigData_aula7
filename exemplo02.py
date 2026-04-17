lista_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']
print(lista_produtos)

for p in lista_produtos:
    print(p)


#Trocando o elemento da lista de acordo com a posição do elemento
lista_produtos[0] = 'PC' 
print(f'Alterar o primeiro elemento {lista_produtos}')


#append adiciona o elemento no final da lista, se for número, não precisa usar as aspas
lista_produtos.append('WebCam') 
print(f'Adicionando elemento {lista_produtos}')


# Removendo produto da lista
lista_produtos.remove('Monitor') 
print(f'Removendo elemento {lista_produtos}')


# Removendo o ultimo elemento da lista
lista_produtos.pop() 
print(f'Removendo o ultimo elemento {lista_produtos}')


# Removendo pela posição do indice (não é um indice nativo do python)
del lista_produtos[0] 
print(f'Removendo pela posição do elemento na lista {lista_produtos}')


print(lista_produtos)



