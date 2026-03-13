while True:

    nota1 = float(input("Digite a nota 1: "))
    nota2 = float(input("Digite a nota 2: "))
    nota3 = float(input("Digite a nota 3: "))

    if 0 <= nota1 <= 10 and 0 <= nota2 <= 10 and 0 <= nota3 <= 10:
        break
    else:
        print("Alguma nota é inválida!!")
        print("Ela deve ser de 0 a 10!!")

soma = nota1 + nota2 + nota3
media = soma / 3

print(f"A soma total das notas é {soma:.1f}")
print(f"A média das 3 notas é {media:.1f}")
if media >= 7.0:
    print("Você foi aprovado!!")
elif media >= 5.0:
    print("Você está de recuperação!!")
else:
    print("Você está reprovado!!")
