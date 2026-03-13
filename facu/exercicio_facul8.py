while True:
    codigo = input("Digite o código (A/B): ")
    preco = float(input("Digite o preço: "))
    desconto = 0

    if codigo == "A":
        desconto = preco / 5
    elif codigo == "B":
        desconto = preco / 10
    else:
        print("Código inexistente!")
        continue

    total_pagar = preco - desconto

    if total_pagar >= 80:
        desconto_bonus = total_pagar * 0.1
        total_pagar = total_pagar * 0.9
        print(f"Desconto Bônus no produto: R${desconto_bonus}")

    print(f"Valor do produto: R${preco}")
    print(f"Desconto no produto: R${desconto}")
    print(f"Total a pagar: R${total_pagar:.2f}")
    break