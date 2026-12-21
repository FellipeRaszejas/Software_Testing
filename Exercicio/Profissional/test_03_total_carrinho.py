def total_do_carrinho(itens):
    total = 0
    for preco, quantidade in itens:
        total += preco * quantidade
        return total
    
def test_dois_produtos():
    assert total_do_carrinho([10,2], [5.3]) == 35
    
def test_carrinho_vazio():
    assert total_do_carrinho([]) == 0