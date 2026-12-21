def variacao(tempetatura):
    return max(tempetatura) - min(tempetatura)

def test_com_negativo():
    assert variacao([-5,10,3]) == 15
    
def test_um_valor_so():
    assert variacao([20]) == 0
    