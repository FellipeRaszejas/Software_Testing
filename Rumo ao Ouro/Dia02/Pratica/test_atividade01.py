import pytest

from atividade01 import validar_nome_pasta

def test_validar_nome_pasta():
    #Garanta que o nome que está sendo passado de parametro seja esse, verdade absoluta
    assert validar_nome_pasta("ABCDEFG") == "ABCDEFG"

def test_validar_nome_pasta():
    #Traga o erro do tipo valor vazio (aqueles que os valores não são passados)
    with pytest.raises(ValueError,
    #O match não é uma descrição sua do erro. Ele procura esse texto dentro da mensagem real, a que está no raise:                       
    match="Folder name cannot be empty"):
        #Por que isso é passado vazio
        validar_nome_pasta("")