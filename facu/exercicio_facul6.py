PRODUTOS = {
    "livro 1": {
        "Livro": "A",
        "Preco": 10.00,
        "Codigo": "A1B2C3D4"
    },
    "livro 2": {
        "Livro": "B",
        "Preco": 20.00,
        "Codigo": "E5F6G7H8"
    },
    "livro 3": {
        "Livro": "C",
        "Preco": 30.00,
        "Codigo": "J9K0L1M2"
    }
}

print(PRODUTOS)
escolha = input("Digite o codigo do livro escolhido: ")
quant_livro = int(input("Digite a quantidade: "))

if escolha == PRODUTOS["livro 1"]["Codigo"]:
    valor = quant_livro * PRODUTOS["livro 1"]["Preco"]
    print(f"Sua compra ficou em R${valor}")

elif escolha == PRODUTOS["livro 2"]["Codigo"]:
    valor = quant_livro * PRODUTOS["livro 2"]["Preco"]
    print(f"Sua compra ficou em R${valor}")

elif escolha == PRODUTOS["livro 3"]["Codigo"]:
    valor = quant_livro * PRODUTOS["livro 3"]["Preco"]
    print(f"Sua compra ficou em R${valor}")

else:
    print("Você digitou algo errado!!")