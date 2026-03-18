# Função genérica para calcular média de qualquer quantidade de notas
def calcular_media(*notas):
    return sum(notas) / len(notas)

# Função para imprimir a média
def imprime_area(Aluno, valor):
    print(f"A média da nota do {Aluno} é {valor}")

# Uso da função
media = calcular_media(6, 8, 4)
imprime_area("Aluno", media)