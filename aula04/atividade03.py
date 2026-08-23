# Uma empresa oferece um bonus aos funcionarios de acordo com o valr de suas vendas no mes.
# Crie um algoritimo que solicie o salário e o valor das vendas e informe o salario final de acordo com o desempenho.
# Considere que: 
# Apartir de 5.000 em vendas, o funcionario recebe um bonus de R$500
# Apartir de 3.000 em vendas, o funcionario recebe um bonus de 250
# Abaixo de  3.000 em vendas, não há bonus 

salario = float(input(f"Informe o salário: "))
vendas = float(input(f"Informe a venda R$: "))

if vendas >= 5000:
    salario += 500                           
    print(f" Salário: {salario}")
elif vendas >= 3000:
    salario += 250 
    print(f"Salário: {salario}")
else:
    print(f"Sálario: {salario} sem bonus.")