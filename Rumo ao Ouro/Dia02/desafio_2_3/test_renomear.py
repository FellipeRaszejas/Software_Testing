"""Desafio 2.3: um teste para cada caminho de renomear_arquivo.

A função tem 5 saídas: 2 raise e 3 return. Cada teste passa por uma delas.
Pasta usada em todos os testes: ["file.txt", "LEIAME"].
"""
import pytest

from renomear import renomear_arquivo

EXISTENTES = ["file.txt", "LEIAME"]


# Caminho 1: nome vazio ou só com espaços -> 1º raise
def test_caminho_1_nome_vazio_e_recusado():
    with pytest.raises(ValueError, match="cannot be empty"):
        renomear_arquivo("   ", EXISTENTES)


# Caminho 2: nome com caractere proibido -> 2º raise
def test_caminho_2_caractere_proibido_e_recusado():
    with pytest.raises(ValueError, match="illegal characters"):
        renomear_arquivo("foto@casa.txt", EXISTENTES)


# Caminho 3: nome repetido COM extensão -> o (1) entra antes do ponto
def test_caminho_3_repetido_com_extensao_ganha_sufixo_antes_do_ponto():
    assert renomear_arquivo("file.txt", EXISTENTES) == "file (1).txt"


# Caminho 4: nome repetido SEM extensão -> o (1) vai no fim
def test_caminho_4_repetido_sem_extensao_ganha_sufixo_no_fim():
    assert renomear_arquivo("LEIAME", EXISTENTES) == "LEIAME (1)"


# Caminho 5: nome que não existe na pasta -> devolve o mesmo nome
def test_caminho_5_nome_livre_volta_igual():
    assert renomear_arquivo("relatorio.txt", EXISTENTES) == "relatorio.txt"
