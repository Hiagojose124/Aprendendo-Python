#Aula11 - Desafio 040
#Curso em video - python
#Resolução:Aquele clássico da Média

nota1 = float(input('Primeiro nota:'))
nota2 = float(input('Segunda nota:'))
media = (nota1 + nota2) / 2
print('Tirando {:.1f} e {:.1f}, a média do aluno é {:.1f}'.format(nota1, nota2, media))
if 7 > media >= 5:
  print('O aluno está em RECUPERAÇÂO.')
elif media < 5:
  print('O aluno está REPROVADO.')
elif media >= 7:
  print('O aluno está APROVADO.')
  
