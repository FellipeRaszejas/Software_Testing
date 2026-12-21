#Função contar vogal que recebe uma plavra
def contar_vogais(palavra):
    #contando vogal
    contador = 0
    #passando letra por letra da palavra e transformar em minusculo para letras maisculas entrarem nessa validação
    for letra in palavra.lower():
        #se qualquer letra estiver dentro de "aeiou" o contador somará mais um
        if letra in "aeiou":
            contador+=1
            return contador
def test_com_maiscula():
    assert contar_vogais("Abacaxi") == 4
    
def test_sem_vogal():
    assert contar_vogais("abacaxi") == 4