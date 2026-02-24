
nota = float(input("Digite uma nota de 0 a 10: "))

if nota < 0 or nota > 10:
    print("Nota inválida! Digite um valor entre 0 e 10.")
else:
    if nota >= 8:
        print("Ótimo")
    elif nota >= 6:
        print("Bom")
    elif nota >= 4:
        print("Regular")
    else:
        print("Insuficiente")
