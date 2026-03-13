nota1 = float(input("Nota da Prova 1: "))
nota2 = float(input("Nota da Prova 2: "))
nota3 = float(input("Nota da Prova 3: "))
nota4 = float(input("Nota da Prova 4: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print(f"Sua média foi {media}")

if media >= 9:
    print("Categoria Einstein")
elif media >= 7.5:
    print("Categoria Experct")
elif media >= 6:
    print("Categoria Bom")
else:
    print("Categoria Péssimo")
