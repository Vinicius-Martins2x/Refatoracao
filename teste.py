from depois import calcular_pedido


def testar_cliente_vip_com_cupom_e_entrega_expressa():
    resultado = calcular_pedido("vip", 600, "PROMO10", "expressa")
    esperado = 450.0

    if resultado == esperado:
        print("Teste 1 passou")
    else:
        print("Teste 1 falhou")


def testar_cliente_comum_com_entrega_normal():
    resultado = calcular_pedido("comum", 400, "", "normal")
    esperado = 390.0

    if resultado == esperado:
        print("Teste 2 passou")
    else:
        print("Teste 2 falhou")


def testar_cliente_sem_desconto_com_retirada():
    resultado = calcular_pedido("comum", 100, "", "retirada")
    esperado = 100

    if resultado == esperado:
        print("Teste 3 passou")
    else:
        print("Teste 3 falhou")


testar_cliente_vip_com_cupom_e_entrega_expressa()
testar_cliente_comum_com_entrega_normal()
testar_cliente_sem_desconto_com_retirada()