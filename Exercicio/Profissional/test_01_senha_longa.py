#função que define senha longa
def senha_longa(senha):
    return len(senha) >= 8

#função de test por começar com test que valida que o resultado tem que ser (Assert) o que estover dentro do parametro é verdadeiro.
#Ele atende aos requisitos de função longa
def test_senha_no_limite():
    assert senha_longa("abcd1234") is True
    
#Função de teste que garante que a senha tenha que ser o resultado(Assert) porém irá retornar false por não atender os requisitos (maior que oito)
def test_senha_curta():
    assert senha_longa("abc") is False