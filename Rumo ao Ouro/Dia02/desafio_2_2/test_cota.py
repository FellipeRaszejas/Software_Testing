"""Desafio 2.2: testes escritos pela REGRA da docstring, e não pelo código.

Regra: o arquivo cabe se for MENOR OU IGUAL ao espaço livre (total - usado).
Nos exemplos, total = 300 e usado = 260, então o espaço livre é 40 MB.
"""
from cota import cabe_na_cota


# [1] Bem abaixo do livre: 10 MB em 40 livres. Cabe
def test_arquivo_menor_que_o_livre_cabe():
    assert cabe_na_cota(260, 300, 10) is True


# [2] Limite exato: 40 MB em 40 livres. Pela regra (MENOR OU IGUAL), cabe
#     Este é o teste obrigatório do desafio
def test_arquivo_do_tamanho_exato_do_livre_cabe():
    assert cabe_na_cota(260, 300, 40) is True


# [3] Logo acima do limite: 41 MB em 40 livres. Não cabe
def test_arquivo_um_mb_maior_que_o_livre_nao_cabe():
    assert cabe_na_cota(260, 300, 41) is False


# [4] Cota já cheia: 0 MB livres, e o arquivo tem 1 MB. Não cabe
def test_cota_cheia_nao_aceita_arquivo():
    assert cabe_na_cota(300, 300, 1) is False


# [5] Arquivo vazio em cota cheia: 0 MB em 0 livres. Pela regra, 0 <= 0, então cabe
def test_arquivo_vazio_cabe_mesmo_com_a_cota_cheia():
    assert cabe_na_cota(300, 300, 0) is True
