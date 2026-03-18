# def saudacao():
#     print("Olá, turma!")

# saudacao()
# saudacao()
# saudacao()

# def calcula_dobro(valor):
#     print(f"O dobro de {valor} é {valor*2}")

# calcula_dobro(20)

# def calcula_area_quadrado(lado):
#     print(f"Area do quadrado de lado {lado} é {lado * lado}")

# calcula_area_quadrado(10)

# def calcula_area_triangulo(base, altura):
#     return base * altura / 2

# def imprime_area(figura, valor):
#     print(f"A area do {figura} é {valor}")

# area = calcula_area_triangulo(6, 8)
# imprime_area("triangulo", area)
# print(type(area))

def mostra_soma(a, b):
    print(a + b)

def retorna_soma(a, b):
    return a + b

x = mostra_soma(2, 3)   # imprime 5, mas x recebe None
y = retorna_soma(2, 3)  # y recebe 5

print(x)
print(y)