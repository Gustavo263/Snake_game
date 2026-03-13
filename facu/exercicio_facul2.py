valor_usina = float(input("Valor da Usina: "))

# 1/3 do valor
pago_avista = valor_usina / 3
valor_divida = valor_usina - pago_avista

# pago em 30 dias
pago_mes = valor_divida / 2
restante_mes = pago_mes

# pago em 60 dias com juros de 5%
parcelas_60dias = restante_mes * 1.05

# total pago
total_pago = pago_avista + pago_mes + parcelas_60dias

# prints
print(f"1/3 do valor pago a vista: {pago_avista:.2f}")
print(f"50% Pago em 30 dias: {restante_mes:.2f}")
print(f"Restante Pago em 60 dias com juros de 5%: {parcelas_60dias:.2f}")
print(f"Acréscimo no valor do produto: {((total_pago/valor_usina)-1)*100:.2f}")
print(f"Total pago na usina: {total_pago:.2f}")
