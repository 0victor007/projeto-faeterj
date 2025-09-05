dic_produtos = {'airpod':2000, 'ipad':9000, 'iphone': 6000, 'macbook': 11000}

#pegar um elemento
print(dic_produtos['iphone'])

# editar um elemento
dic_produtos['iphone'] = dic_produtos['iphone'] * 1.3
print(dic_produtos['iphone'])

#quantidades de item 
print(len(dic_produtos) )

#retirar um item do dicionario
dic_produtos.pop('ipad')
print(dic_produtos)

#adicionar um item
dic_produtos['apple watch'] = 2500
print(dic_produtos)

#verificar se um item existe no dicionario


#verificar se uma chave existe

if 'iphone' in dic_produtos:
    print('existe produto')
else:
    print('nao existe')

#verificar se um valor existe nos valores do dicionario
 
#if 9000 in dic_produtos.values():
 #   print('existe')
#else:
#    print('nao existe')


#nome_produto = input("nome do produto: ")
#preco_produto = input('preço do produto: ')

#cadastrar o novo produto (se o produto nao existir)
#caso o produto exista ele vain editar o produto

#nome_produto = nome_produto.lower()
#preco_produto = float(preco_produto)

#dic_produtos[nome_produto] = preco_produto
#print(dic_produtos)

#alem disso: o progama tem que no final atualizar o preço de todos
# os produtos para os novos valores que sao de 10% a mais do que o preço do original


for produto in dic_produtos:
    
    novo_preco = dic_produtos[produto] * 2.0
    dic_produtos[produto] = novo_preco
    
print(dic_produtos)