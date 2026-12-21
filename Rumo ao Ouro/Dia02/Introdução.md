# Introdução ao pytest

Pytest é um programa que roda suas conferencias por você

Iria substituir a IA fazendo cada teste manualmente (antigamente seria você)

## Assert

É incontestavel

`assert 2+2 = 4` - qualquer coisa diferente disso. Falha

## Nomes

| Onde | Exemplo | Regra |
|---|---|---|
| **Arquivo** | `test_placa.py` | Pytest procura arquivos iniciados em `test_` ou finalizados em `_test.py` |
| **Função** | `test_placa_vazia` | Dentro deles, só roda funções com `test_` |

```python
import pytest

from placa import validar_placa


def test_placa_valida():
    assert validar_placa("ABC1D23") == "ABC1D23"


def test_placa_vazia():
    with pytest.raises(ValueError, match="Placa vazia"):
        validar_placa("")
```

## `pytest.raises` - Verificação de erro

**O teste passa se o erro acontecer**

- `with pytest.raises(ValueError)` -> Espero um valueError aqui dentro
- `match="Placa vazia"` -> "E a mensagem precisa conter isso"

Por que sem a mensagem qualquer ValueError seruvuruam até de regras alheias

`Asser validar_placa("") == "Placa vazia"` não funciona: A função lanã a mensagem, não a devolve

## Come true

| Comando | O que faz |
|---|---|
| `pytest -v` | Roda tudo e mostra o nome de cada teste |
| `pytest -k vazia` | Roda só os testes com "vazia" no nome |
| Setinha verde | Roda só aquele teste |

## Leitura de falhas

```text
>       assert validar_placa("ABC1D23") == "ABC1D24"
E       AssertionError: assert 'ABC1D23' == 'ABC1D24'
```

| Símbolo ou lado | Significa |
|---|---|
| `>` | Marca a linha que falhou |
| `E` | explicação do erro |
| **Esquerda** | o que veio |
| **Direita** | o que você esperava |

| Mensagem | Significa |
|---|---|
| `AssertionError` | O valor veio diferente |
| `DID NOT RAISE` | Você esperava um erro, e ele não aconteceu |
| `Regex pattern did not match` | O erro aconteceu, mas com outra mensagem |

## Cuidado com o input

O seu `atividade01.py` da placa tem um `input` solto no fim. O `import` roda o arquivo inteiro, e o pytest para com erro. Ponha essa parte dentro de:

```python
if __name__ == "__main__":
    placa = input("Placa: ")
    # ... o try/except continua aqui
```

### Por que cuidado com o input

O teste só quer **pegar a função** `validar_placa`. Mas o `import` não pega só um pedaço: ele roda o arquivo inteiro, de cima para baixo.

| O que o `import` encontra | O que acontece |
|---|---|
| `def validar_placa(placa):` | Guarda a função |
| `placa = input("Placa: ")` | **Executa**: para e espera alguém digitar |

No pytest não há ninguém para digitar. Ele para antes de rodar qualquer teste:

```text
OSError: pytest: reading from stdin while output is captured!
```

**O que o `if` resolve:** todo arquivo Python tem uma variável pronta, `__name__`, que diz como ele foi aberto.

| Como o arquivo foi aberto | Valor de `__name__` | O `input` roda? |
|---|---|---|
| Executado direto: `python placa.py` | `"__main__"` | Sim |
| Importado por um teste | `"placa"`, o nome do arquivo | Não |

Então `if __name__ == "__main__":` quer dizer: **"só faça isto se eu for o arquivo principal"**.
