"""Desafio 3.2: validar_nome_pasta parametrizado com as linhas do CSV."""
import pytest

from leitor import load_csv
from validar import validar_nome_pasta

# [1] Lido uma vez, na coleta. Cada dict vira um caso de teste
LINHAS = load_csv("nomes_pasta.csv")


def id_do_caso(linha):
    """Nome legível de cada caso no relatório do pytest."""
    # [2] Sem isso, o caso do nome vazio teria um id em branco no relatório
    return linha["nome"] or "<vazio>"


@pytest.mark.parametrize("linha", LINHAS, ids=[id_do_caso(linha) for linha in LINHAS])
def test_validar_nome_pasta_com_dados_do_csv(linha):
    # [3] "valido" é o TEXTO "True" ou "False". bool("False") daria True,
    #     então a conversão compara o texto
    valido = linha["valido"] == "True"

    if valido:
        # [4] Válido: a função devolve o próprio nome
        assert validar_nome_pasta(linha["nome"]) == linha["nome"]
    else:
        # [5] Inválido: espera o ValueError com o trecho da mensagem que está no CSV
        with pytest.raises(ValueError, match=linha["palavra_chave"]):
            validar_nome_pasta(linha["nome"])
