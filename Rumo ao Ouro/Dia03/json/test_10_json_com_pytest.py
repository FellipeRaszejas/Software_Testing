import json

import pytest


# [1] Função testada: lê um JSON de configuração e devolve a porta
def ler_porta(texto):
    config = json.loads(texto)
    if "porta" not in config:
        raise ValueError("Configuração sem porta")
    return config["porta"]


# [2] Caso certo
def test_le_a_porta():
    assert ler_porta('{"porta": 18600}') == 18600


# [3] Texto que nem é JSON: o próprio json lança JSONDecodeError
def test_texto_invalido():
    with pytest.raises(json.JSONDecodeError):
        ler_porta("porta=18600")


# [4] JSON válido, mas sem a chave: a nossa regra lança ValueError
def test_sem_porta():
    with pytest.raises(ValueError, match="sem porta"):
        ler_porta('{"host": "127.0.0.1"}')


# [5] tmp_path: grava e lê de volta em uma pasta temporária
def test_ida_e_volta_em_arquivo(tmp_path):
    arquivo = tmp_path / "config.json"
    original = {"porta": 18600, "debug": False}
    arquivo.write_text(json.dumps(original), encoding="utf-8")
    assert json.loads(arquivo.read_text(encoding="utf-8")) == original

# Rode com: pytest -v test_10_json_com_pytest.py
# Esperado: 4 passed
