"""Desafio 3.3: cabe_na_cota parametrizado com os casos do JSON.

Resposta: o bug de ontem aparece no caso "limite_exato".
Arquivo de 40 MB com 40 MB livres: pela regra (menor OU IGUAL) cabe, mas a função devolve False,
porque cota.py usa "<" no lugar de "<=". O código não foi corrigido, igual ao desafio 2.2.
"""
import pytest

from cota import cabe_na_cota
from leitor import load_json

# [1] Lista de dicts lida do JSON. "esperado" já é bool, e os números já são int
CASOS = load_json("cotas.json")


# [2] ids usa o campo "id" de cada caso: folga, estoura, limite_exato, um_acima_do_limite
@pytest.mark.parametrize("caso", CASOS, ids=[caso["id"] for caso in CASOS])
def test_cabe_na_cota_com_dados_do_json(caso):
    resultado = cabe_na_cota(caso["usado"], caso["total"], caso["arquivo"])
    # [3] "is" porque o esperado é exatamente True ou False
    assert resultado is caso["esperado"]
