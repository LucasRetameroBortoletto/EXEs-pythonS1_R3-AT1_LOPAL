#Exe.1
altura = float(input("Digite a altura em metros (ex: 1.75): ")) #solicita a altura do usuario
peso = float(input("Digite o peso em quilogramas (ex: 70.5): ")) #solicita o peso do usuario

imc = peso / (altura ** 2)

print(f"Seu IMC é: {imc:.2f}")