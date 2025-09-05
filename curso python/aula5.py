lista_vendas = [1000, 2000 , 500, 1900 ,700]

meta = 1200
percentual_bonus = 0.1

for venda in lista_vendas:

    if venda >= meta:
        bonus = percentual_bonus * venda
    else:
        bonus = 0
    print(bonus)

