# Uma loja estabeleceu uma meta de R$ 1.000 em vendas para o mês.
# Crie um algoritmo que solicite o valor total das vendas e informe, se a meta foi atingida ou não.

meta = 1000
vendas = float(input('Informe o valor das vendas: '))

if vendas >= meta:
    print('Meta atingida')
else:
    print('Meta não foi atingida')