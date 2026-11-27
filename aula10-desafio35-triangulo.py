#Aula10 - Desafio 035 - Analisado Triângulo 
#Curso em video - Python
#Resolução:Verifica se 3 segmentos podem formar um Triângulo

print('-=' * 20)
print('Analisador de Triângulo')
print('-=' * 20)
n1 = float(input('Primeiro segmento: '))
n2 = float(input('Segundo segmento: '))
n3 = float(input('Terceiro segmento: '))
if n1 < n2 + n3 and n2 < n1 + n3 and n3 < n1 + n2:
  print('Os segmento acima PODEM FORMAR um triângulo!')
else:
  print('Os segmento acima NÂO PODEM FORMAR um triângulo!')
  
