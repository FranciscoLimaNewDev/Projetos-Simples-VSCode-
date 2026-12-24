# Programa que calcula a quantidade de tinta necessária para pintar uma parede, sabendo que cada litro de tinta pinta 2 metros quadrados.
LarguraM = float(input('Digite a largura em metros da parede: '))
AlturaM = float(input('Digite a altura em metros da parede: '))
AreaM = LarguraM * AlturaM
Tinta = AreaM / 2   
print('base=', LarguraM, 'altura=', AlturaM, 'Área=', AreaM, 'litros de tinta necessarios=', Tinta)                             