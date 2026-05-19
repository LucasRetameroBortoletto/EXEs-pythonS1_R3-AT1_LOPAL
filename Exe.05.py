#Exe.5
salarioPorHora = float(input("Digite o salario recebido por hora: "))
horasDeTrabalho = int(input("Digite a quantidade de horas trabalhadas: "))

SalarioTotalPorMes = salarioPorHora * horasDeTrabalho #calcula o salario total por mês

impostoDeRenda = SalarioTotalPorMes * 11/100 #calcula apenas o valor do imposto de renda
inss = SalarioTotalPorMes * 8/100 #calcula apenas o valor do inss
sindicato = SalarioTotalPorMes * 5/100 #calcula apenas o valor p/ sindicato

TotalDeDescontos = impostoDeRenda + inss + sindicato # faz a soma de todos os descontos

print(f"O salario bruto por mês é: {SalarioTotalPorMes}")
print(f"O imposto de renda é: {impostoDeRenda}")
print(f"O inss é: {inss}")
print(f"O desconto p/ o sindicato é: {sindicato}")
print(f"O salario liquido é: {SalarioTotalPorMes - TotalDeDescontos}") # a conta p/ o salario liquido é feita direta no print dentro de chaves