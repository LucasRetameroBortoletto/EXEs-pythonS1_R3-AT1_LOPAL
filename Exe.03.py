#Exe.3
emailCompleto = input("Digite seu endereço de email")

if '@' in emailCompleto :  #verifica se o caractere @ está presente em "email"
    dominioEmail = emailCompleto.split('@')[1] #se a condição for verdadeira então a linha se dividirá em duas partes
                                        # e o @ será o delimitador. [1] -> representa o segundo "termo da lista"
    print(f"O dominio de seu email é: {dominioEmail}")
else:
    print("Este é um endereço de email inválido")