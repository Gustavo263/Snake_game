salario = float(input("Digite o salário: R$"))
venda = float(input("Digite o valor em R$ de vendas desse mês: R$"))

if 55000 <= venda <= 100000:
    comissao = (2 / 100) * venda
    print(f"Comissão de 2%")
    print(f"Salário final: R${salario + comissao}")
if venda < 55000:
    comissao = 100
    print(f"Comissão de R${comissao}")
    print(f"Salario final: R${salario + comissao}")
if venda > 100000:
    comissao = 5000
    print(f"Comissão de R${comissao}")
    print(f"Salario final: R${salario + comissao}")


