while True:
    mes = int(input("Digite numericamente o mês: "))
    ano = int(input("Digite o ano que estamos: "))
    dias = 0
    meses_list = [4, 6, 9, 11]

    ano_bissexto = False
    if (ano % 400 == 0 ) or (ano % 4 == 0  and ano % 100 != 0):
        ano_bissexto = True

    if mes == 2:
        if ano_bissexto:
            dias = 29
        else:
            dias = 28
        break

    if mes in meses_list:
        dias = 30
        break

    if mes < 1 or mes > 12:
        print("Mês inválido!")
    else:
        dias = 31
    break

print(f"Estamos em ano Bissexto? {ano_bissexto}")
print(f"Mês: {mes}")
print(f"Dias do mês: {dias}")
print(f"Ano: {ano}")