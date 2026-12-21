def contar_palavras(frase):
    return len(frase.split())

def test_frase():
    assert contar_palavras("eu gosto muito de python") == 4
    
def test_espacos_sobrando():
    assert contar_palavras(" oi  mundo ") == 2