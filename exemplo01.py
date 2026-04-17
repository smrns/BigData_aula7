lista_vazia_meses = [] # É assim que cria uma lista vazia
lista_meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'] 


print(lista_meses[0]) # Imprime a primeira posição da lista
print(lista_meses[6]) # Imprime a sexta posição da lista (setimo elemento da lista)
print(lista_meses[-1]) # Imprime o ultimo elemento da lista
print(lista_meses[-2]) # Imprime o penultimo elemento da lista

# Fatiamento
print(lista_meses[2:]) # Imprime a partir do indice 2 até o final
print(lista_meses[3:]) # Imprime do inicio ao (3-1)
print(lista_meses[2:4]) # Imprime a partir do indice 2 até o 4-1



# print(lista_vazia_meses)
print(lista_meses)


# For em lista
for m in lista_meses:
    print(m)