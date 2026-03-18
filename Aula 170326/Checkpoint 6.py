def preco_final(preco, desconto_percentual):
    desconto = (desconto_percentual /100) * preco
    return preco - desconto

resultado = preco_final(100, 10)

print(resultado)
