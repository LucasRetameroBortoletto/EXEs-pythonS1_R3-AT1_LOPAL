#Exe.6
ano = int(input("Digite algum ano: "))
# Um ano é bissexto se:
# 1. É divisível por 4 E não é divisível por 100
# 2. OU se é divisível por 400 (exceção para viradas de século)

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print("Bissexto")
else:
    print("Não bissexto")
