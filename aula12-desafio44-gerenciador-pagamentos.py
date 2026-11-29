#Aula11 - Desafio 044
#Curso em video - Python
#Resolução:Gerenciador de Pagamentos

print('{:=^40}'.format(' LOJA DO HIAGO '))
preco = float(input('preço das compras:R$ '))
print('''FORMAS DE PAGAMENTO 
[ 1 ] a vista dinheiro / cheque
[ 2 ] a vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x no cartão''')
opcao = int(input('Qual é a opção?'))
if opcao == 1:
  total = preco - (preco * 10 / 100)
elif opcao == 2:
  total = preco - (preco * 5 / 100)
elif opcao == 3:
  total = preco
  parcela = total / 2
  print('Sua compra será parcelado em 2x de R${:.2f} SEM JUROS'.format(parcela))
elif opcao == 4:
  total = preco + (preco * 20 / 100)
  totparc = int(input('Quantas parcelas?'))
  parcela = total / totparc
  print('Sua compra será parcelada em {}x de R${:.2f} COM JUROS'.format(totparc, parcela))
else:
  total = preco
  print('OPÇÂO INVALIDA de pagamento. Tente novamente!)
print('Sua compra de R${:.2f} vai custa R${:.2f} no final.'.format('preco, total'))
