nome = "Vithoria"

if nome == "Alaska":
    print("Olá, Alaska!")
elif nome == "Sky":
    print("Olá, Sky!")
else:
    print("\nNome desconhecido!")


#-------------------------------

nome = "Vithoria"
comentou = True

if nome == "Vithoria" and comentou == True:
    print("\nOlá, Vithoria!")
else:
    print("Nome desconhecido")

#-------------------------------

if nome == "Vithoria" or nome == "Alaska":
    print("\nOlá pessoal")
else:
    print("Erro de Identificação")


#-------------------------------

valor_compra = float(input(f'Digite o valor da compra: R$ '))
print(f'Valor total da compra: R$ {valor_compra}')

if valor_compra > 250:
    desconto = valor_compra * 0.16
    valor_final = valor_compra - desconto
    print(f'Valor com DESCONTO de 16%: R$ {valor_final:.2f}')
else:
    print('Valor da compra é igual ou menor que R$250, sem desconto.')

#-------------------------------

valor_compra = float(input(f'Digite o valor da compra: R$ '))
print(f'Valor total da compra é: R$')

if valor_compra == 200:
    desconto = valor_comnpra * 0.10
    valor_final = valor_compra - desconto
    print(f'Valor com DESCONTO de 10%: R$ {valor_final:.2f}')
elif valor_compra == 300:
    desconto = valor_compra * 0.20
    valor_final = valor_compra - desconto
    print(f'Valor com DESCONTO de 20%: R$ {valor_final:.2f}')
else:
    print('Compre 200 ou 300 para obter desconto!')
