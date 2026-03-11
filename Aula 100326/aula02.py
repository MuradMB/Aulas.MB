idade = 17
tem_carteira = True

pode_dirigir = idade >= 18 and tem_carteira

if not pode_dirigir:
    print("Não pode dirigir")
else:
    print("Pode dirigir")