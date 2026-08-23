# Uma instituição de ensino precisa calcula a média bimestral dos alunos.
#  A avaliação é composta por Teste e Prova.
# Crie um algoritmo que solicite as duas notas ao usuário,calcule a média e imprima 
#o  resultado no final

teste = float(input('Informe a nota do Teste: '))
prova = float(input('Informe a nota da Prova: '))

media = (teste + prova ) / 2
print(media)