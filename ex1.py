import math
#Leituras
assinates = int(input('Digite a quantidade d assinantes: '))
mensalidade = float(input('Digite  valor da mensalidade: '))
taxa = float(input(' Digite a taxa de crescimento mensal: '))
meses = int(input('Digite a quantidade de meses da projeçao: '))
#processamento
assinantes_finais = assinates * math.pow((1 + taxa), meses) 
receita_final = assinantes_finais * mensalidade
#saida
print(f'Assinantes estimados: {assinantes_finais:.0f}')
print(f'Receita estimada: R${receita_final:.2f}')