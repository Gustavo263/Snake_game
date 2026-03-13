salario = float(input("Digite o valor do seu salário: R$  "))
tempo_empresa = int(input("Digite quantos anos você está em sua empresa: "))
financiamento_desejado = float(input("Digite o valor desejado do seu financiamento: "))

if financiamento_desejado <= 4 * salario:
    juros = 2 / 100
    if tempo_empresa >= 3:
        juros = juros - (0.5/100)

    valor_juros = financiamento_desejado * juros
    total = valor_juros + financiamento_desejado
    parcela = 3

    if financiamento_desejado >= 5000:
        parcela = 6

    valor_parcelas = total / parcela
    print(f"Valor financiado: R${financiamento_desejado}")
    print(f"Total a ser pago pelo financiamento: R${total}")
    print(f"Valor em R$ de juros a ser pago: R${valor_juros}")
    print(f"Número de parcelas: {parcela}")
    print(f"Valor de cada parcela: R${valor_parcelas}")

else:
    print("Financiamento não concedido!!")
