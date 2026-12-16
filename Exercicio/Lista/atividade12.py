pedidos = ["Hambúrguer", "Pizza", "Batata Frita", "Suco"]

quantidade = len(pedidos)
contador = 0

while (contador < quantidade):
    contador += 1
    print(f"LISTA ATUAL: {pedidos}")
    
    pedido_da_vez = pedidos.pop(0)
    print(f"Preparando pedido {pedido_da_vez}")
    