#Exe.4
import math # importamos a biblioteca para utilizar o math.ceil
area = float(input("Digite a area a ser pintada em M²: "))

litrosDeTinta = area / 3 #como cada litro de tinta pinta 3M2, dividimos a variavel area por 3
capacidadeLata = 18 # definimos a quantidade da lata de tinta para 18L

quantidadeLatasDeTinta = math.ceil(litrosDeTinta / capacidadeLata) #math ceil sempre arredonda o valor para cima considerando o inteiro mais proximo


precoTotal = quantidadeLatasDeTinta * 80.00
print(f"Precisara de {quantidadeLatasDeTinta} latas de tinta, e o valor sera de: {precoTotal} ")