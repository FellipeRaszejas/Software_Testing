def palavra_mais_longa(frase):
    return max(frase.split(), key=len)

def test_mais_longa():
    assert palavra_mais_longa("Um gato dorminhoco") == "dorminhoco"
    
def test_empate_fica_a_primeira():
    assert palavra_mais_longa('sol lua mar') == 'sol'