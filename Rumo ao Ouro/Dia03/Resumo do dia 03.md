# Resumo do dia 03: CSV, parametrize e a primeira função da D1

**Tema:** ler dados de teste de um arquivo CSV e transformar cada linha em um caso de teste.

**Resultado:** a função `_load_rename_rows()` do `test/test_file_management.py` da prova D1 ficou pronta. O teste 02 passou de **0 casos** para **6 casos**, um por linha do `rename_boundary.csv`.

## Sumário

1. [O que aprendi](#1-o-que-aprendi)
2. [O que apliquei](#2-o-que-apliquei)
3. [O código desenvolvido, comentado](#3-o-código-desenvolvido-comentado)
4. [Antes e depois](#4-antes-e-depois)
5. [Os erros no caminho](#5-os-erros-no-caminho)
6. [Próximos passos](#6-próximos-passos)

Documentos do dia, na mesma pasta: [Conteúdo](Cont%C3%A9udo.md), [Módulo csv: outras funções](Modulo%20csv%20-%20outras%20funcoes.md), [parametrize](parametrize.md) e [JSON em Python](JSON%20em%20Python.md).

---

## 1. O que aprendi

### Python

| Assunto | O essencial |
|---|---|
| **Módulo `csv`** | `reader` e `writer` trabalham com listas. `DictReader` e `DictWriter` trabalham com dicts, pelo nome da coluna |
| **`DictReader`** | Sem `fieldnames`, a primeira linha do arquivo vira as chaves de cada dict |
| **Objeto arquivo** | É o que o `open()` devolve: a "porta aberta" para o arquivo, e não o nome dele. Tem `.read()` ou `.write()` |
| **`newline=""`** | Sempre que abrir um arquivo para o `csv`. O módulo cuida das quebras de linha sozinho |
| **`encoding="utf-8"`** | No Python 3.10, no Windows, o padrão é a codificação do sistema. Sem `encoding`, acentos e outros alfabetos podem ser lidos errado |
| **Todo valor lido do CSV é `str`** | Um número vem como `'20'`. Um campo vazio vem como `''`, e não como `None` |
| **`list(...)`** | Percorre um iterador inteiro e devolve uma lista. `list(reader)` é o mesmo que um `for` com `append` |
| **`print` × `return`** | `print` mostra na tela para uma pessoa. `return` entrega o valor ao código que chamou a função. Sem `return`, a função devolve `None` |
| **`return` dentro do `for`** | Encerra a função na primeira volta. Para devolver tudo, o `return` fica fora do `for` |
| **`Path(__file__).parent`** | A pasta do arquivo que está rodando. Com `/`, junta pedaços do caminho. Assim o caminho funciona de qualquer pasta |
| **JSON** | `dumps` e `loads` trabalham com texto. `dump` e `load` trabalham com arquivo |

### pytest

| Assunto | O essencial |
|---|---|
| **`@pytest.mark.parametrize`** | Roda o mesmo teste uma vez para cada item de uma lista |
| **DDT**, *Data-Driven Testing* | Os casos vêm de um arquivo, como um CSV, e não escritos no código |
| **As duas fases** | **Coleta**: o pytest lê o arquivo e os decoradores, e chama o `_load_rename_rows()`. **Execução**: depois, roda o corpo de cada teste |
| **Lista vazia** | `parametrize` com `[]` **pula** o teste: `got empty parameter set`. Não falha, e nada é testado |
| **`python -m pytest`** | Garante que o pytest rode com o Python do `venv`. O comando `pytest` sozinho pode cair no Python do Windows |

### Versões: documentação nova × prova

| Na documentação | Na prova (Python 3.10, pytest 7.3.1) |
|---|---|
| `open` lê em UTF-8 por padrão | Só a partir do Python 3.15. Informe sempre o `encoding` |
| `csv.QUOTE_NOTNULL` e `QUOTE_STRINGS` | Não existem: vieram no 3.12 |
| Configuração do pytest em `pytest.toml` | Não é lida. Use `pytest.ini` |

## 2. O que apliquei

O arquivo `test/test_file_management.py` da D1 veio com esta função vazia:

```python
def _load_rename_rows():
    """TODO(competitor): load test/data/csv/rename_boundary.csv and return a list of dict rows (one dict per line)
    for parametrize below."""
    return []  # replace with your CSV loading implementation
```

Ela alimenta o teste 02:

```python
@pytest.mark.parametrize("row", _load_rename_rows())
def test_02_file_rename_special_characters(self, db, unique_name, row):
```

O caminho completo, do arquivo até o teste:

```text
test/data/csv/rename_boundary.csv
        │
        ▼
_load_rename_rows()   → abre, lê com DictReader e devolve [dict, dict, dict, dict, dict, dict]
        │
        ▼
@pytest.mark.parametrize("row", ...)   → cria 6 execuções do teste 02
        │
        ▼
test_02(row)   → cada execução recebe UM dict em row
```

## 3. O código desenvolvido, comentado

### A função

O código é o meu, como está no arquivo. Os comentários explicam cada linha.

```python
def _load_rename_rows():
    # [1] Ferramentas: csv lê o arquivo, Path monta o caminho
    import csv
    from pathlib import Path

    # [2] Path(__file__).parent é a pasta deste arquivo: test/
    #     O / junta os pedaços até chegar ao CSV: test/data/csv/rename_boundary.csv
    #     Assim, o caminho funciona de qualquer pasta de onde o pytest for rodado
    caminho = Path(__file__).parent / "data" / "csv" / "rename_boundary.csv"

    # [3] open devolve o objeto arquivo
    #     newline='' deixa o csv cuidar das quebras de linha
    #     encoding="utf-8" lê certo os nomes em outros alfabetos (chinês, russo...)
    #     with fecha o arquivo sozinho no fim do bloco
    with open(caminho, newline='', encoding="utf-8") as csvfile:
    # função reader para guardar cada arquivo em um dicionario
            # [4] DictReader: a primeira linha vira as chaves, e cada linha seguinte vira um dict
            #     list(...) percorre o arquivo inteiro e junta os dicts em uma lista
            #     return entrega a lista ao parametrize, que cria um caso por item
            #     Fica DENTRO do with, enquanto o arquivo ainda está aberto
            return list (csv.DictReader(csvfile))
```

**Ajustes de estilo para a próxima versão.** Nenhum quebra o código:

| Hoje | Melhor | Por quê |
|---|---|---|
| `import` dentro da função | No topo do arquivo, junto com `pytest` e `allure` | É o padrão do Python. Quem lê o arquivo vê as dependências logo no começo |
| `return` com 12 espaços | 8 espaços: 4 a mais que o `with` | É o padrão de recuo |
| `list (csv...)` | `list(csv...)` | Sem espaço entre o nome da função e o parêntese |
| Comentário "guardar cada arquivo" | "guardar cada **linha**" | Cada dict é uma linha do CSV, e não um arquivo |

### O teste que usa a função

```python
@allure.story("Test Case 2: File Rename and Special Character Handling (Boundary)")
@allure.title("test_02_file_rename_special_characters")
# [5] Na COLETA, o pytest chama _load_rename_rows() e recebe a lista de 6 dicts
#     Cada dict vira uma execução separada deste teste
@pytest.mark.parametrize("row", _load_rename_rows())
def test_02_file_rename_special_characters(self, db, unique_name, row):
    with allure.step("Step 1. Test Data Design: Create rename_boundary.csv file for reading boundary scenario rename data"):

        # You can add or edit if you need.
        # [6] row já é UM dict, entregue pelo parametrize
        #     Não é preciso ler o CSV de novo aqui dentro
        #     print mostra a linha recebida (aparece com pytest -s)
        print(f"Test data row: {row}")
```

## 4. Antes e depois

### O código

No mesmo arquivo: `_load_rename_rows()` já lendo o CSV, e `_load_batch_rows()` ainda com `return []`.

![Código: a função pronta e a função ainda vazia](prints/07_codigo_load_rename_rows_pronto_e_load_batch_rows_vazio.jpg)

### Antes: `return []`

O `_load_batch_rows()` ainda está como o `_load_rename_rows()` estava de manhã. Rodando o teste 03 pela seta verde do PyCharm:

![Antes: 1 test ignored, 1 skipped](prints/08_ANTES_test_03_com_return_vazio_1_skipped.jpg)

| O que aparece | Significa |
|---|---|
| `collected 1 item` | O pytest criou um caso "vazio", só para registrar o pulo |
| `1 test ignored` e `1 skipped` | O teste **não rodou** |

O motivo, clicando em `(row0)`:

![Antes: got empty parameter set](prints/09_ANTES_motivo_got_empty_parameter_set.jpg)

```text
SKIPPED (got empty parameter set ['row'], function test_03_file_batch_operations ...)
```

Em português: "a lista de casos do `row` veio vazia". Não é falha. É pior: parece que está tudo bem, e nada foi testado.

### Depois: o CSV lido

Rodando no terminal do PyCharm, com o `venv` ativo:

```powershell
python -m pytest -v -s test/test_file_management.py -k test_02
```

![Depois: 6 passed, um dict por linha do CSV](prints/10_DEPOIS_test_02_com_csv_6_passed.jpg)

| O que aparece | Significa |
|---|---|
| `test_02_...[row0]` a `[row5]` | Seis execuções, uma por linha do CSV |
| `Test data row: {'original_name': '', ...}` | O dict que cada execução recebeu. Os valores vazios são `''`, porque o CSV ainda só tem a coluna `description` |
| `6 passed, 3 deselected` | Os 6 casos do teste 02 rodaram. Os outros 3 testes do arquivo foram deixados de fora pelo `-k test_02` |

Os 6 passam porque o corpo do teste ainda é só um `print`. O que foi testado hoje é a **leitura do arquivo**.

## 5. Os erros no caminho

| Tentativa | O que eu fiz | O erro | O que aprendi |
|---|---|---|---|
| 1 | Pus a leitura do CSV **dentro do teste** | `IndentationError` no `with`, e o código nunca rodaria | O `parametrize` precisa da lista na **coleta**, antes de o teste existir. A leitura vai no `_load_rename_rows()` |
| 2 | Movi para a função, mas com `print` | `FileNotFoundError`, depois `NameError: 'row'`, depois `TypeError: 'NoneType' object is not iterable` | `print` não entrega nada. Sem `return`, a função devolve `None` |
| 3 | Troquei por `return`, dentro do `for` | Devolveria só a primeira linha, como tupla | `return` dentro do `for` encerra a função na primeira volta. `list(...)` resolve |
| 4 | Função certa. Rodei com `pytest` | `ModuleNotFoundError: No module named 'sqlalchemy'` | O comando `pytest` caiu no Python do Windows, porque o `venv` da prova não tem `pytest.exe`. Use `python -m pytest` |

O erro da tentativa 4, como apareceu:

```text
C:\Users\WebTecnologia\AppData\Local\Programs\Python\Python310\lib\site-packages\_pytest\config\__init__.py:328: ...
ImportError while loading conftest '...\mock_cloud_drive\test\conftest.py'.
test\conftest.py:21: in <module>
    from sqlalchemy import create_engine
E   ModuleNotFoundError: No module named 'sqlalchemy'
```

A pista está no caminho da primeira linha: `AppData\...\Python310` é o Python do Windows, e não o `venv`.

## 6. Próximos passos

1. **`_load_batch_rows()`**: a mesma função, lendo `batch_operations.csv`. O certo é `collected 8 items` no teste 03.
2. **Preencher o `rename_boundary.csv`**: as colunas `original_name`, `new_name` e `expected_result`, com nomes em outros alfabetos, espaços, `@`, nome repetido e nome vazio. `expected_result` aceita só `success`, `suffix` ou `fail`.
3. **Converter os textos do `batch_operations.csv`**: colunas como `include_invalid_id`, depois de preenchidas, chegam como `'True'` ou `'False'`, que são textos. `bool('False')` dá `True`, então a conversão precisa comparar o texto.
4. **Passos 2 e 3 do teste 02**: usar o `row` para chamar o `rename_file` e a API.
