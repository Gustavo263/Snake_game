print("""
M - Matutino
V - Vespertino
N - Noturno
""")
print("------------//------------")
print("""
G - Gerente
F - Funcionário
""")
print("------------//------------")

salario_minimo = float(input("Salário mínimo: R$"))
codigo = int(input("Código: "))
horas = int(input("Número de horas trabalhadas: "))
turno = input("Turno (M/V/N): ").upper()
categoria = input("Categoria (G/F): ").upper()

# VALOR DA HORA TRABALHADA
if categoria == "G" and turno == "N":
    valor_hora = salario_minimo * 0.06
elif categoria == "G" and turno in ("M", "V"):
    valor_hora = salario_minimo * 0.04
elif categoria == "F" and turno == "N":
    valor_hora = salario_minimo * 0.02
elif categoria == "F" and turno in ("M", "V"):
    valor_hora = salario_minimo * 0.01
else:
    print("Turno ou categoria inválidos!")
    exit()



# AUXÍLIO ALIMENTAÇÃO
if salario_minimo <= 800:
    auxilio = salario_minimo * 0.25
elif salario_minimo <= 1200:
    auxilio = salario_minimo * 0.20
else:
    auxilio = salario_minimo * 0.15

salario_final = salario_minimo + auxilio

print("------------//------------")
print(f"Código: {codigo}")
print(f"Horas trabalhadas: {horas}")
print(f"Valor da hora: R${valor_hora:.2f}")
print(f"Salário inicial: R${salario_minimo:.2f}")
print(f"Auxílio alimentação: R${auxilio:.2f}")
print(f"Salário final: R${salario_final:.2f}")
