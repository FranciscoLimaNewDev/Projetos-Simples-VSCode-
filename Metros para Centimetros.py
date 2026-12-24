#Conversor de Medidas
Metros = input('Digite o valor em metros: ')
cm = float(Metros) * 100
mm = float(Metros) * 1000
dm = float(Metros) * 10
print('O media de {:.0f}cm, {:.0f}dm e {:.0f}mm'.format(cm, dm, mm))