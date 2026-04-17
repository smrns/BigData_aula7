vendas = []
meta = 1000.00
limite_proximo = 700.00

print('--- Entrada de Dados ---')

for i in range(1, 11):
    valor = float(input(f'Informe o valor da venda {i}: R$ '))
    vendas.append(valor)

print('\n--- Resultado Final ---')

# Exibição e Classificação
for i in range(len(vendas)):
    valor_venda = vendas[i]
    
    if valor_venda >= meta:
        status = "Meta Atingida"
    elif valor_venda >= limite_proximo:
        status = "Sinalizado: Próximo da Meta"
    else:
        status = "Abaixo do esperado"
    
    print(f"Venda {i + 1}: R$ {valor_venda:.2f} - {status}")

# -------------------------------------------------------------------------------------------------------------
# Exemplo do professor
    
vendas = []
META = 1000 # Constante, é aquilo que não muda e no python as constantes são com letra maiuscula
META_MINIMA = 700

for i in range(3):
    valor = float(input(f'Informe o valor da venda: R$ '))
    vendas.append(valor)

print(f'Vendas registradas: {vendas}')

for v in vendas:
    if v >= 1000: #Ai colocaria a constante aqui, igual meu exemplo acima
        print(f'Venda de R$ {v} - Meta Atingida')
    elif v >= 700:
        print(f'Venda de R$ {v} - Próximo da Meta')
    else:
        print(f'Venda de R$ {v} - Abaixo do Esperado')

print('--- Programa Encerrado!!! ---')




















