temperatura = float(input("Informe a temperatura atual: "))

if temperatura < 15:
    print("Está Frio")
elif 15 <= temperatura <= 25:
    print("Está Agradável")
else:
    print("Está Quente")
