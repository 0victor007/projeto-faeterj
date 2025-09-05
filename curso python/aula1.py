# inputs
#

#faturamento = float(input('escreva o faturamento:'))
#ptint(imposto)

#listas

vendas = [100,300,750,120,880]

#somas dos elementos
total_vendas = sum(vendas)
print(total_vendas)
#tamanho da lista
quantidades_vendas = len(vendas)
print(quantidades_vendas)

print(max(vendas))
print(min(vendas))
print(vendas[3])

lista_produtos = ['celular', 'airpod', 'ipad', 'macbook']

#produto_procurado = input('pesquise pelo nome do produto: ')
#produto_procurado = produto_procurado.lower()

#print(produto_procurado in lista_produtos)

#adicionar um item 
lista_produtos.append('pc gamer')
print(lista_produtos)

#remover um item 
lista_produtos.remove('ipad')
print(lista_produtos)

lista_produtos.pop(0)
print(lista_produtos)
#editar um item
preços =[2000, 5000 , 9000]
preços[0] = preços[0] * 2.0
print(preços)
#contar quantas vezes um item aparece na lista
lista_produtos = ['celular', 'airpod', 'ipad', 'macbook', 'celular']
print(lista_produtos.count('celular'))
#ordenar uma lista
lista_produtos.sort()
print(lista_produtos)