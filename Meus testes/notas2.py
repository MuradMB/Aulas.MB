media = int(input("Digite sua média:"))

if media >= 9 :
    conceito = "A"
elif media >= 8 :
    conceito = "B"
elif media >= 7 :
    conceito = "C"
elif media >= 6 :
    conceito = "D"
else:
    conceito = "F"
print(f"Conceito: {conceito}")