# uma instituição de ensino precisa calcular a média bimestral dos alunos.
# a avaliação é composta por teste e prova.
# crie um algoritmo que solicite as duas notas ao usuario, calcule a média e imprima o resultado.

# entrada

teste = float(input("Digite a nota do teste: "))
prova = float(input("Digite a nota da prova: "))

# desenvolvimento 

soma_teste_prova = teste + prova
media_bimestre = soma_teste_prova / 2

# saída

print(f"A nota final do bimestral é: {media_bimestre:.2f}")  
