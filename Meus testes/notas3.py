nota1 = 7.0
nota2 = 5.5
nota3 = 4.0

media = (nota1 + nota2 + nota3) /3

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

print(f"Média: {media}, Conceito: {conceito}")

if media >= 6.0:
  print("Aprovado")
else:
  print("Reprovado")