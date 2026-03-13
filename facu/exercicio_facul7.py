REGIAO = {
    1: {"regiao": "Sul",         "frete": 1.00, "desconto": 0.10},
    2: {"regiao": "Sudeste",     "frete": 1.20, "desconto": 0.12},
    3: {"regiao": "Centro-Oeste","frete": 1.30, "desconto": 0.13}
}

# Entradas
numero_regiao = int(input("Digite sua região (1-Sul, 2-Sudeste, 3-Centro-Oeste): "))
if numero_regiao not in REGIAO:
    print("Região inválida!")
    raise SystemExit

quant_pecas = int(input("Quantidade de peças: "))
km = float(input("Distância em km: "))
# como o enunciado não diz o preço do litro, pedimos:
preco_litro = float(input("Preço do litro de combustível (R$): "))

rastreador = input("Deseja rastreamento? (S/N): ").strip().upper()
taxa_rastreamento = 200.0 if rastreador == "S" else 0.0

# Dados da região selecionada
info = REGIAO[numero_regiao]
base_rate = info["frete"]
desconto_pct = info["desconto"]

# Cálculo do frete por peças
if quant_pecas <= 1000:
    frete_pecas = quant_pecas * base_rate
    valor_desconto = 0.0
    detalhe_pecas = f"{quant_pecas} * {base_rate:.2f}"
else:
    primeira_parte = 1000 * base_rate
    excedente = quant_pecas - 1000
    preco_excedente = base_rate * (1 - desconto_pct)
    segunda_parte = excedente * preco_excedente
    frete_pecas = primeira_parte + segunda_parte
    valor_desconto = excedente * (base_rate - preco_excedente)  # valor efetivamente descontado
    detalhe_pecas = (f"1000 * {base_rate:.2f}  +  {excedente} * {preco_excedente:.3f}")

# Cálculo do frete por km (combustível)
frete_km = km * preco_litro

# Total
total = frete_pecas + frete_km + taxa_rastreamento

# Impressão detalhada (cada etapa em sua própria linha)
print("\n--- DETALHAMENTO DO FRETE ---")
print("Região:", info["regiao"])
print("Tarifa por peça (base): R$", f"{base_rate:.2f}")
print("Desconto aplicado (percentual):", f"{desconto_pct*100:.0f}%", "\n")

print("Cálculo das peças:", detalhe_pecas)
print("Frete peças: R$", f"{frete_pecas:.2f}")
print("Valor desconto (total sobre excedente): R$", f"{valor_desconto:.2f}")

print("\nDistância (km):", km)
print("Preço do litro (R$):", f"{preco_litro:.2f}")
print("Frete km (combustível): R$", f"{frete_km:.2f}")

print("\nTaxa rastreamento: R$", f"{taxa_rastreamento:.2f}")
print("-------------------------------")
print("Valor final do frete: R$", f"{total:.2f}")
