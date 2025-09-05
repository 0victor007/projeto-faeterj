vendas = 1400
meta = 1300

# > maior que 
# < menor que
#>= maior ou igual 
#< menor ou igual
#== igual
#!= diferente

if vendas > meta:
    print('vendedor ganhou bonus')
    print('bateu a meta de vendas')
    bonus = 0.1 * vendas
    print('bonus do vendedor:', bonus)
else:
    print('vendedor nao ganha bonus')
    print('nao bateu as metas')

print('eu sou foda')

#2 parte

vendas = 2100
vendas_empresa = 10000
meta_empresa = 20000
meta1 = 1300 #ganhar 10%
meta2 = 2000 #ganhar 13%

if vendas >= 2000 and vendas_empresa >= meta_empresa:
    bonus = 0.13 * vendas
elif vendas >=1300 and vendas_empresa >= meta_empresa:
    bonus = 0.1 * vendas
else:
    bonus = 0

print('bonus:', bonus)

lista_produtos = ['airpod', 'ipad', 'celular', 'macbook']
produto_procurado = input ('procure um produto: ')
produto_procurado = produto_procurado.lower()

if produto_procurado in lista_produtos:
    print('produto no estoque')
else:
    print('nao temos esse produto')