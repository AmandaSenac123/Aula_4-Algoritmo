tempo = float(input('Tempo de casa: '))
salario = float(input('Salário: '))
setor = input('Informe o Setor: ').upper()
print(setor)

# No exemplo abaixo, para acontecer o aumento maior, as duas condições
# precisam ser atendidas ao mesmo tempo: o setor precisa ser 'A' e o
# tempo precisa ser maior ou igual a 3.
#
# AND significa "E" - todas as condições precisam ser verdadeiras, 
# para entrar no if
if setor == 'A' and tempo >= 3:  
    aumento = salario * 0.18
    reajuste = '18%'

else:
    aumento = salario * 0.09
    reajuste = '9%'

novo_salario = salario + aumento

print("\n======= RESULTADO =======")
print(f'Aumento de {aumento}')
print(f'Reajuste de {reajuste}')
print(f'Salário reajustado {novo_salario}')