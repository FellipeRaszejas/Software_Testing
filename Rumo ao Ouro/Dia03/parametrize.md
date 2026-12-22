# Como parametrizar fixtures e funções de teste

Fontes: [Como parametrizar fixtures e funções de teste](https://docs.pytest.org/en/stable/how-to/parametrize.html) e [Como marcar funções de teste com atributos](https://docs.pytest.org/en/stable/how-to/mark.html). A documentação mostra o pytest 9. Os exemplos abaixo foram executados no **pytest 7.3.1**, a versão da prova, e as diferenças estão marcadas.

## Sumário

1. [O que é parametrizar](#1-o-que-é-parametrizar)
2. [`@pytest.mark.parametrize`](#2-pytestmarkparametrize)
3. [Lendo a falha de um caso parametrizado](#3-lendo-a-falha-de-um-caso-parametrizado)
4. [Marcadores: `pytest.mark`](#4-marcadores-pytestmark)
5. [Parametrizar uma classe ou o arquivo inteiro](#5-parametrizar-uma-classe-ou-o-arquivo-inteiro)
6. [Marcar um caso só: `pytest.param`](#6-marcar-um-caso-só-pytestparam)
7. [Lista de casos vazia](#7-lista-de-casos-vazia)
8. [Todas as combinações: empilhar `parametrize`](#8-todas-as-combinações-empilhar-parametrize)
9. [`pytest_generate_tests`](#9-pytest_generate_tests)
10. [Diferenças entre o pytest 9 e o 7.3.1](#10-diferenças-entre-o-pytest-9-e-o-731)

---

## 1. O que é parametrizar

> **Parametrizar:** processo de definir variáveis, regras ou critérios (os parâmetros) para configurar um sistema.

O pytest permite parametrização de testes em vários níveis:

| Ferramenta | Parametriza |
|---|---|
| `@pytest.fixture` | Funções de fixture |
| `@pytest.mark.parametrize` | Funções e classes de teste |
| `pytest_generate_tests` | Qualquer teste, com regras próprias |

## 2. `@pytest.mark.parametrize`

O **decorador** `@pytest.mark.parametrize` permite definir múltiplos conjuntos de argumentos e parâmetros na função ou classe de teste. Tal decorador integrado permite a parametrização de argumentos para uma função de teste. O exemplo abaixo verifica se uma determinada entrada leva a uma saída esperada:

```python
# content of test_expectation.py
import pytest


@pytest.mark.parametrize("test_input,expected", [("3+5", 8), ("2+4", 6), ("6*9", 42)])
def test_eval(test_input, expected):
    assert eval(test_input) == expected
```

O decorador `@parametrize` define três tuplas `(test_input, expected)` diferentes, para que a função `test_eval` seja executada três vezes, usando-as em sequência.

| Parte | O que é |
|---|---|
| `"test_input,expected"` | Os nomes dos parâmetros, em **um texto só**, separados por vírgula |
| `[(...), (...), (...)]` | Uma lista de casos. Cada tupla tem um valor para cada nome |
| `def test_eval(test_input, expected)` | Os parâmetros da função têm os **mesmos nomes** |

**Cuidado com a mutação.** Os valores dos parâmetros são passados para os testes tal como estão, sem qualquer cópia. Por exemplo, se você passar uma lista ou um dicionário como valor de parâmetro e o código do caso de teste o modificar, as modificações serão refletidas nas chamadas subsequentes do caso de teste.

> **Observação:** por padrão, o pytest escapa quaisquer caracteres não ASCII usados em strings Unicode para parametrização, pois isso apresenta diversas desvantagens. Se você deseja usar strings Unicode na parametrização e visualizá-las no terminal sem escape, utilize esta opção no seu arquivo de configuração:
>
> ```ini
> [pytest]
> disable_test_id_escaping_and_forfeit_all_rights_to_community_support = true
> ```
>
> No entanto, tenha em mente que isso pode causar efeitos colaterais indesejados e até mesmo erros, dependendo do sistema operacional utilizado e dos plugins instalados. Portanto, use por sua conta e risco.

**Sobre o `eval`:** ele executa um texto como código Python. Serve para o exemplo da documentação, mas nunca deve receber dados de fora em código real.

## 3. Lendo a falha de um caso parametrizado

```text
$ pytest
=========================== test session starts ============================
collected 3 items

test_expectation.py ..F                                              [100%]

================================= FAILURES =================================
____________________________ test_eval[6*9-42] _____________________________

test_input = '6*9', expected = 42

    @pytest.mark.parametrize("test_input,expected", [("3+5", 8), ("2+4", 6), ("6*9", 42)])
    def test_eval(test_input, expected):
>       assert eval(test_input) == expected
E       AssertionError: assert 54 == 42
E        +  where 54 = eval('6*9')

test_expectation.py:6: AssertionError
========================= short test summary info ==========================
FAILED test_expectation.py::test_eval[6*9-42] - AssertionError: assert 54...
======================= 1 failed, 2 passed in 0.12s ========================
```

Somente um par de valores de entrada e saída falha na função de teste simples. É possível ver os valores de entrada e saída no rastreamento da pilha de chamadas.

Lendo com o roteiro do `Lendo erros do pytest.md`:

| Onde | O que diz |
|---|---|
| `..F` | Os dois primeiros casos passaram, o terceiro falhou |
| `test_eval[6*9-42]` | Entre colchetes, o **id** do caso: os valores usados, ligados por `-` |
| `test_input = '6*9', expected = 42` | Os valores exatos que esse caso recebeu |
| `assert 54 == 42` | Veio 54, eu esperava 42 |

**Quem está errado?** O **teste**: 6 × 9 é 54, então o esperado está errado.

## 4. Marcadores: `pytest.mark`

Com `pytest.mark`, você consegue definir metadados em suas funções de teste. Exemplos:

| Marcador | O que faz |
|---|---|
| `usefixtures` | Usa fixtures em uma função ou classe de teste |
| `filterwarnings` | Filtra determinados avisos de uma função de teste |
| `skip` (pular) | Sempre ignora uma função de teste |
| `skipif` | Ignora uma função de teste se uma determinada condição for atendida |
| `xfail` | Produz um resultado de "falha esperada" se uma determinada condição for atendida |
| `parametrize` (parametrizar) | Executa várias chamadas para a mesma função de teste |

É fácil criar marcadores personalizados ou aplicar marcadores a classes ou módulos de teste inteiros. Esses marcadores podem ser usados por plugins e também são comumente usados para selecionar testes na linha de comando, com a opção `-m`.

### Registro de marcas

Você pode registrar marcas personalizadas no seu arquivo de configuração. **No pytest 7.3.1**, use o `pytest.ini`:

```ini
[pytest]
markers =
    slow: marks tests as slow (deselect with '-m "not slow"')
    serial
```

Depois, `pytest -m slow` roda só os testes marcados com `@pytest.mark.slow`, e `pytest -m "not slow"` roda todos os outros.

## 5. Parametrizar uma classe ou o arquivo inteiro

O `parametrize` sobre uma **classe** vale para todos os métodos de teste dela:

```python
@pytest.mark.parametrize("n,expected", [(1, 2), (3, 4)])
class TestClass:
    def test_simple_case(self, n, expected):
        assert n + 1 == expected

    def test_weird_simple_case(self, n, expected):
        assert (n * 1) + 1 == expected
```

Para parametrizar todos os testes de um **módulo**, isto é, do arquivo inteiro, atribua à variável global `pytestmark`:

```python
import pytest

pytestmark = pytest.mark.parametrize("n,expected", [(1, 2), (3, 4)])


class TestClass:
    def test_simple_case(self, n, expected):
        assert n + 1 == expected

    def test_weird_simple_case(self, n, expected):
        assert (n * 1) + 1 == expected
```

Nos dois casos, são **4 execuções**: 2 métodos × 2 casos.

## 6. Marcar um caso só: `pytest.param`

Também é possível marcar casos individuais dentro do `parametrize`, por exemplo com o marcador embutido `xfail`:

```python
# content of test_expectation.py
import pytest


@pytest.mark.parametrize(
    "test_input,expected",
    [("3+5", 8), ("2+4", 6), pytest.param("6*9", 42, marks=pytest.mark.xfail)],
)
def test_eval(test_input, expected):
    assert eval(test_input) == expected
```

Executando:

```text
$ pytest
collected 3 items

test_expectation.py ..x                                              [100%]

======================= 2 passed, 1 xfailed in 0.12s =======================
```

O caso que antes causava falha agora aparece como `xfailed`: um teste que já se esperava que falhasse.

## 7. Lista de casos vazia

Se os valores passados ao `parametrize` resultarem em uma lista vazia, por exemplo quando são gerados dinamicamente por uma função, o comportamento do pytest é definido pela opção `empty_parameter_set_mark`.

**No pytest 7.3.1, o padrão é pular o teste.** Conferido:

```text
SKIPPED [1] test_e.py:3: got empty parameter set ['row'], function test_x at test_e.py:2
```

É o que acontece hoje com o `_load_rename_rows()` da D1: enquanto ele devolver `[]`, o teste 02 é pulado, e não falha. Para transformar isso em falha, que é mais seguro:

```ini
[pytest]
empty_parameter_set_mark = fail_at_collect
```

## 8. Todas as combinações: empilhar `parametrize`

Para obter todas as combinações de vários argumentos parametrizados, empilhe decoradores `parametrize`:

```python
import pytest


@pytest.mark.parametrize("x", [0, 1])
@pytest.mark.parametrize("y", [2, 3])
def test_foo(x, y):
    pass
```

São **4 execuções**, uma por combinação: `test_foo[2-0]`, `test_foo[2-1]`, `test_foo[3-0]` e `test_foo[3-1]`. O id mostra primeiro o `y`, o decorador mais perto da função.

## 9. `pytest_generate_tests`

A função `pytest_generate_tests` permite definir esquemas de parametrização ou extensões personalizadas.

Quando for implementar um esquema de parametrização, ou adicionar dinamismo para determinar os parâmetros ou o escopo de uma fixture, você pode usar o *hook* `pytest_generate_tests`, que é chamado ao coletar uma função de teste. Através do objeto `metafunc` passado como parâmetro, você pode inspecionar o contexto do teste e chamar `metafunc.parametrize` para causar a parametrização.

> **Hook** (gancho): uma função com nome definido pelo pytest, que ele mesmo chama em um momento certo. Você só escreve o corpo.

Por exemplo, digamos que queremos executar um teste que receba entradas de texto, definidas por meio de uma nova opção de linha de comando do pytest. Primeiro, um teste simples que aceita um argumento `stringinput`:

```python
# content of test_strings.py


def test_valid_string(stringinput):
    assert stringinput.isalpha()
```

Agora, um arquivo `conftest.py` que cria a opção de linha de comando e parametriza a função de teste:

```python
# content of conftest.py


def pytest_addoption(parser):
    parser.addoption(
        "--stringinput",
        action="append",
        default=[],
        help="list of stringinputs to pass to test functions",
    )


def pytest_generate_tests(metafunc):
    if "stringinput" in metafunc.fixturenames:
        metafunc.parametrize("stringinput", metafunc.config.getoption("stringinput"))
```

| Parte | O que faz |
|---|---|
| `pytest_addoption` | Cria a opção `--stringinput`. `action="append"` junta cada uso em uma lista |
| `pytest_generate_tests` | Roda para cada teste coletado |
| `"stringinput" in metafunc.fixturenames` | Só age nos testes que pedem `stringinput` |
| `metafunc.parametrize(...)` | Cria um caso para cada texto passado na linha de comando |

> **Observação:** o `pytest_generate_tests` também pode ser implementado diretamente em um módulo de teste ou dentro de uma classe de teste. Diferentemente de outros hooks, o pytest o detecta nesses locais também. Outros hooks devem estar em um arquivo `conftest.py` ou em um plugin.

Executando com dois textos:

```text
$ pytest -q --stringinput="hello" --stringinput="world" test_strings.py
..                                                                   [100%]
2 passed in 0.12s
```

Com um texto que resulta em falha:

```text
$ pytest -q --stringinput="!" test_strings.py
F                                                                    [100%]
================================= FAILURES =================================
___________________________ test_valid_string[!] ___________________________

stringinput = '!'

    def test_valid_string(stringinput):
>       assert stringinput.isalpha()
E       AssertionError: assert False
E        +  where False = <built-in method isalpha of str object at 0xdeadbeef0001>()
E        +    where <built-in method isalpha of str object at 0xdeadbeef0001> = '!'.isalpha

test_strings.py:4: AssertionError
========================= short test summary info ==========================
FAILED test_strings.py::test_valid_string[!] - AssertionError: assert False
1 failed in 0.12s
```

`'!'.isalpha()` é `False`, porque `!` não é letra.

## 10. Diferenças entre o pytest 9 e o 7.3.1

| Item | Na documentação (pytest 9) | Na prova (pytest 7.3.1) |
|---|---|---|
| Arquivo de configuração | `pytest.toml`, com `markers = [...]` | **Não é lido.** Use `pytest.ini`, com um marcador por linha |
| Saída dos exemplos | `pytest-9.x.y` no cabeçalho | `pytest-7.3.1`. O resto da saída é igual |

Conferido: no pytest 7.3.1, um marcador registrado em `pytest.toml` não aparece em `pytest --markers`, e o mesmo marcador em `pytest.ini` aparece.
