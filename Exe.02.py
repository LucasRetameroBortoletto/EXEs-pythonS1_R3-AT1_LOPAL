#Exe.2
nomeCompleto = input("Digite seu nome completo: ")
nomeDivido = nomeCompleto.split(' ') #O método split divide a string sempre que encontra um espaço.
primeiroNome = nomeDivido[0] #Pega o primeiro "termo" da lista (lista essa "nome_completo")
print(f"Olá, {primeiroNome}!") #printa a variavel primeiro_nome