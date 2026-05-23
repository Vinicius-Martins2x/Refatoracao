def calcular_desconto_cliente(tipo_cliente, valor):
    if tipo_cliente == "vip":
        if valor > 500:
            return 0.20
        return 0.10

    if tipo_cliente == "comum" and valor > 300:
        return 0.05

    return 0


def calcular_desconto_cupom(cupom):
    if cupom == "PROMO10":
        return 0.10
    return 0


def calcular_frete(entrega):
    fretes = {
        "expressa": 30,
        "normal": 10,
        "retirada": 0
    }

    return fretes.get(entrega, 0)


def calcular_pedido(tipo_cliente, valor, cupom, entrega):
    desconto_cliente = calcular_desconto_cliente(tipo_cliente, valor)
    desconto_cupom = calcular_desconto_cupom(cupom)

    desconto_total = desconto_cliente + desconto_cupom

    total = valor - (valor * desconto_total)
    total += calcular_frete(entrega)

    return total


if __name__ == "__main__":
    print("Pedido cliente VIP:", calcular_pedido("vip", 600, "PROMO10", "expressa"))
    print("Pedido cliente comum:", calcular_pedido("comum", 400, "", "normal"))
    print("Pedido sem desconto:", calcular_pedido("comum", 100, "", "retirada"))