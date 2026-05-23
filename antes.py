def calcular_pedido(tipo_cliente, valor, cupom, entrega):
    desconto = 0

    if tipo_cliente == "vip":
        if valor > 500:
            desconto = 0.20
        else:
            desconto = 0.10
    elif tipo_cliente == "comum":
        if valor > 300:
            desconto = 0.05

    if cupom == "PROMO10":
        desconto += 0.10

    total = valor - (valor * desconto)

    if entrega == "expressa":
        total += 30
    elif entrega == "normal":
        total += 10

    return total


if __name__ == "__main__":
    print("Pedido cliente VIP:", calcular_pedido("vip", 600, "PROMO10", "expressa"))
    print("Pedido cliente comum:", calcular_pedido("comum", 400, "", "normal"))
    print("Pedido sem desconto:", calcular_pedido("comum", 100, "", "retirada"))