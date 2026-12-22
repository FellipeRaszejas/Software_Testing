"""Desafio 2.1: seis testes para validar_nome_pasta (validar.py, copiado do dia 01)."""
import pytest

from validar import validar_nome_pasta


# ============ Nomes válidos: a função devolve o próprio nome ============

# [1] Caso comum: nome simples, sem nada proibido
def test_nome_simples_e_aceito():
    assert validar_nome_pasta("Document") == "Document"


# [2] Números e sublinhado não estão na lista de proibidos
def test_nome_com_numero_e_sublinhado_e_aceito():
    assert validar_nome_pasta("photos_2024") == "photos_2024"


# [3] Limite: 254 é o MAIOR tamanho aceito, porque a regra recusa 255 ou mais (>= 255)
def test_nome_com_254_caracteres_e_aceito():
    nome = "x" * 254
    assert validar_nome_pasta(nome) == nome


# ============ Nomes inválidos: a função lança ValueError ============

# [4] Vazio: a primeira barreira. O match confere um trecho da mensagem
def test_nome_vazio_e_recusado():
    with pytest.raises(ValueError, match="cannot be empty"):
        validar_nome_pasta("")


# [5] Caractere proibido: a barra é um dos ILEGAIS
def test_nome_com_barra_e_recusado():
    with pytest.raises(ValueError, match="illegal characters"):
        validar_nome_pasta("a/b")


# [6] Limite: 255 é o MENOR tamanho recusado. Junto com o [3], prova a fronteira exata
def test_nome_com_255_caracteres_e_recusado():
    with pytest.raises(ValueError, match="too long"):
        validar_nome_pasta("x" * 255)
