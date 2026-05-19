#
numero1 = int(input("Digite um numero inteiro: "))
numero2 = int(input("Digite um numero inteiro: "))
numero3 = int(input("Digite um numero inteiro: "))

maiorValor = 0
numeroDoMeio = 0
menorValor = 0
#Cada bloco de if - elif- else descobre um valor dentre os 3 (menor, meio, maior)

#descobre o ultimo valor (o maior deles)
if numero1 > numero2 and numero1 > numero3:
    maiorValor = numero1
elif numero2 > numero1 and numero2 > numero3:
    maiorValor = numero2
else:
    maiorValor = numero3
#descobre o primeiro valor (o menor deles)
if numero1 < numero2 and numero1 < numero3:
    menorValor = numero1
elif numero2 < numero1 and numero2 < numero3:
    menorValor = numero2
else:
    menorValor = numero3
#descobre o valor do meio (e meio entre eles)
if (numero1 > numero2 and numero1 < numero3) or (numero1 < numero2 and numero1 > numero3):
    numeroDoMeio = numero1
elif (numero2 > numero1 and numero2 < numero3) or (numero2 < numero1 and numero2 > numero3):
    numeroDoMeio = numero2
else:
    numeroDoMeio = numero3
#é necessario utilizar o or, pois se o usuario digitar os valores ao "contrario" (a ordem deles) o programa iria exibir dois repetidamente como [1, 1 , 3]
# e não [1, 2, 3]
print(menorValor, numeroDoMeio, maiorValor)