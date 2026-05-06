valor_compra = float(input(f'Digite o valor da compra: R$ '))

if valor_compra == 200:
   print(f'Valor total da compra: R$ {valor_compra}')
   desconto = valor_compra * 0.10
   valor_final = valor_compra - desconto
   print(f'Você ganhou DESCONTO de 10%. Total: R$ {valor_final}')

elif valor_compra == 300:
   print(f'Valor total da compra: R$ {valor_compra}')
   desconto = valor_compra * 0.20
   valor_final = valor_compra - desconto
   print(f'Você ganhou DESCONTO de 20%. Total: R$ {valor_final}')

else:
   print(f'Valor da compra: R$ {valor_compra}')