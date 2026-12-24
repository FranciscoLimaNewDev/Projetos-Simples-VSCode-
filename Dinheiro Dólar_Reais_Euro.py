#Conversor de Reais para Dólares e Euros
Real =float(input('Digite o valor da sua carteira em R$: '))
Dolar = Real/5.65
Euro = Real/6.03
print('Com R${:.2f} você pode comprar US${:.2f}'.format(Real, Dolar))
print('Com R${:.2f} você pode comprar €{:.2f}'.format(Real, Euro))