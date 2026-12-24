# Remember: Rumo ao Ouro, dias 1 a 3

Resumo único para refrescar a memória. O detalhe de cada assunto está nos documentos indicados no fim.

⚠️ = ponto em que já me confundi.

## Sumário

1. [Tratamento de erros](#1-tratamento-de-erros)
2. [pytest](#2-pytest)
3. [parametrize](#3-parametrize)
4. [Arquivos e pathlib](#4-arquivos-e-pathlib)
5. [CSV](#5-csv)
6. [JSON](#6-json)
7. [API MockCloudDrive](#7-api-mockclouddrive)
8. [Postman](#8-postman)
9. [Funções úteis](#9-funções-úteis)
10. [Ambiente virtual](#10-ambiente-virtual)
11. [Base de Python em uma tabela](#11-base-de-python-em-uma-tabela)
12. [Teste rápido](#12-teste-rápido)
13. [Onde está o detalhe](#13-onde-está-o-detalhe)

---

## 1. Tratamento de erros

| Peça | O que faz |
|---|---|
| `try` | Tenta rodar. Se uma linha falhar, o resto do bloco é pulado |
| `except` | **Captura** o erro. O Python desce na ordem escrita e usa o **primeiro** compatível |
| `else` ⚠️ | Roda só se **não** deu erro |
| `finally` | Roda **sempre** |
| `as e` | Dá um nome ao erro, para ler a mensagem |
| `raise` ⚠️ | **Lança** um erro e interrompe a função |

```python
def dobro(n):
    if n < 0:
        raise ValueError("negativo")  # lança e para aqui
    return n * 2                      # entrega o valor


try:
    x = dobro(5)
except ValueError as e:
    print(e)
else:
    print(x)      # 10
finally:
    print("fim")  # fim
```

- ⚠️ **`return` entrega um valor. `raise` lança um erro.** Em `x = dobro(-5)`, o `x` nem chega a ser criado.
- ⚠️ **exception** é o erro. **`except`** é quem captura. **traceback** é o registro do caminho até o erro.
- **Ordem dos `except`:** do específico para o genérico. Um `except Exception` no topo captura tudo antes.
- **Traceback:** leia de baixo para cima. A última linha traz o tipo e a mensagem.
- **Erro de sintaxe** no arquivo não é capturado: o programa nem começa.

| Erro | Causa comum |
|---|---|
| `ValueError` | Tipo certo, valor inválido: `int("abc")` |
| `TypeError` | Tipo errado: `"2" + 2` |
| `NameError` | Nome que não existe |
| `IndexError` / `KeyError` | Posição ou chave que não existe |
| `FileNotFoundError` | Arquivo não encontrado |

## 2. pytest

**O que é:** um programa que repete as conferências por mim. Decidir **o que** conferir continua sendo meu trabalho.

| Regra de nome | Exemplo |
|---|---|
| Arquivo começa com `test_` ou termina com `_test.py` | `test_placa.py` |
| Função começa com `test` | `test_placa_vazia` |

```python
import pytest


def validar_placa(placa):
    if placa.strip() == "":
        raise ValueError("Placa vazia")
    return placa


def test_placa_valida():
    assert validar_placa("ABC1D23") == "ABC1D23"  # veio == esperado


def test_placa_vazia():
    with pytest.raises(ValueError, match="Placa vazia"):  # passa se o erro acontecer
        validar_placa("")
```

- ⚠️ `=` **guarda**. `==` **pergunta**. O `assert` precisa da pergunta.
- **`match`:** confere a mensagem. Sem ele, outro `ValueError` faria o teste passar pelo motivo errado. Ele lê **regex**: evite `( ) . ? *` ou use `re.escape`.
- **`input` solto:** o `import` roda o arquivo inteiro, e o teste trava nele. Coloque dentro de `if __name__ == "__main__":`.

| Comando | O que faz |
|---|---|
| `python -m pytest -v` | Roda tudo e mostra cada teste. Usa o Python do `venv` ativo |
| `python -m pytest -k vazia` | Só os testes com "vazia" no nome |
| `python -m pytest -s` | Mostra os `print` |

| Resultado | Significa |
|---|---|
| `passed` | Passou |
| `failed` | Rodou, e a conferência não bateu |
| `error` | Nem conseguiu rodar |
| `skipped` | Foi pulado: **nada foi testado** |
| `deselected` | Ficou de fora por causa do `-k` |
| `DID NOT RAISE` | Eu esperava um erro, e ele não veio |

**Falhou? Pergunte: quem está errado, a função ou o valor esperado?**

**Teste no limite:** é onde os bugs se escondem. No desafio da cota, 10 e 41 passavam. Só o 40, igual ao espaço livre, mostrou que o código usava `<` no lugar de `<=`.

**Relato de bug:** regra, o que eu esperava, o que aconteceu, linha suspeita e como reproduzir.

## 3. parametrize

Roda o **mesmo teste uma vez por caso**. Se um caso falhar, os outros continuam.

```python
import pytest


@pytest.mark.parametrize("a,b,esperado", [(5, 5, 10), (5, 15, 20)])
def test_soma(a, b, esperado):
    assert a + b == esperado
```

- Os nomes vão em **um texto só** e são iguais aos parâmetros da função.
- **DDT** (*Data-Driven Testing*): os casos vêm de um arquivo, como um CSV.
- **Lista vazia `[]`:** o teste é **pulado**, sem falhar. Parece tudo bem, mas nada foi testado.
- A lista é lida na **coleta**, antes de o teste rodar. Por isso a leitura do CSV fica fora do teste.

## 4. Arquivos e pathlib

| Modo | Nome | Se não existe | Se existe |
|---|---|---|---|
| `r` | *read* | Erro | Lê |
| `w` | *write* | Cria | **Apaga tudo** |
| `a` | *append* | Cria | Escreve **no fim** |
| `x` ⚠️ | *exclusive* | Cria | Erro: protege o arquivo |

```python
from pathlib import Path

PASTA = Path(__file__).parent  # a pasta deste script
caminho = PASTA / "dados.txt"  # a barra junta os pedaços

with open(caminho, "w", encoding="utf-8") as arquivo:
    arquivo.write("ação\n")
```

- **`with`:** fecha o arquivo ao sair do bloco, mesmo com erro. Não captura o erro.
- ⚠️ **`encoding="utf-8"`:** evita acentos quebrados.
- ⚠️ **`newline=""`:** sempre no CSV. Evita linhas em branco no Windows.
- `open` só abre a porta. Os dados vêm quando eu leio, com `.read()` ou `for`.

## 5. CSV

| | Lê | Escreve |
|---|---|---|
| Com **lista** | `reader` | `writer` |
| Com **dict** | `DictReader` | `DictWriter` |

```python
import csv
from pathlib import Path

caminho = Path(__file__).parent / "pessoas.csv"

with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.DictWriter(arquivo, fieldnames=["nome", "idade"])
    writer.writeheader()
    writer.writerow({"nome": "Ana", "idade": 20})

with open(caminho, newline="", encoding="utf-8") as arquivo:
    linhas = list(csv.DictReader(arquivo))

print(linhas)  # [{'nome': 'Ana', 'idade': '20'}]
```

- **`DictReader`:** o cabeçalho vira as chaves, e cada linha vira um dict.
- **`DictWriter`:** faz o contrário. O `fieldnames` é obrigatório.
- ⚠️ **Todo valor lido é `str`:** `"20" == 20` é `False`. Converta com `int(...)`.
- ⚠️ **`bool("False")` é `True`:** texto não vazio conta como verdadeiro. Compare o texto: `row["ativo"] == "True"`.
- **Campo a mais** vai para o `restkey`. **Campo a menos** recebe o `restval`.
- `return` dentro do `for` devolve só a primeira linha. Use `list(...)`.

## 6. JSON

É **texto** para trocar dados. O body do Postman é JSON.

| | Texto (com **s** de *string*) | Arquivo (sem **s**) |
|---|---|---|
| Python → JSON | `dumps` | `dump` |
| JSON → Python | `loads` | `load` |

- `True`, `False` e `None` viram `true`, `false` e `null`.
- Só aceita **aspas duplas**.
- Tupla volta como lista, e toda chave vira texto.
- `ensure_ascii=False` mantém os acentos. `indent=4` organiza as linhas.
- JSON inválido lança `JSONDecodeError`, que é filho de `ValueError`.

## 7. API MockCloudDrive

```text
Postman
   │  pedido
   ▼
schema        o FORMATO está certo?     não → 422
   ▼
rota          recebe e chama o core
   ▼
core          a REGRA permite?          não → ValueError → 400
   ▼
model         a tabela no banco
   ▼
resposta      o JSON que volta          200 ou 201
```

| Camada | Arquivo | No MVC |
|---|---|---|
| Schema | `schemas/request.py` | Fora do MVC: confere a entrada |
| Rota | `api/v1/file.py` | **Controller** ⚠️ |
| Core | `core/file_manager.py` | Fora do MVC: camada de regras (*service*) |
| Model | `models/file.py` | **Model** ⚠️ |
| Resposta | JSON | **View** ⚠️ |

| Status | Significa |
|---|---|
| 200 / 201 | Funcionou / criou. No 200, confira também o body |
| 400 | O **core** recusou: regra |
| 404 | Arquivo não encontrado, só no download |
| 422 | O **schema** recusou: formato |
| 500 | Erro não previsto |

⚠️ Aqui, renomear um arquivo que não existe dá **400**, e não 404.

**Criar pasta:** `POST /api/folder/create`. As barreiras, em ordem: nome vazio, tamanho, caractere proibido, pasta repetida.

**Renomear arquivo:** `PUT /api/file/rename`. São três dados, cada um de um lugar:

| Dado | De onde vem |
|---|---|
| `file_id` | Da URL, aba **Params** |
| `new_name` | Do **Body**, em JSON |
| `db` | Do `Depends(get_db)`: é a **conexão** com o banco |

- `db.add` separa, `db.commit` **grava**, `db.refresh` lê de volta com o id.
- `.first()` devolve a primeira linha, ou `None`.
- Nome repetido ganha `(1)` antes da extensão.
- Nome vazio (`""`) dá **400** ao criar pasta e **422** ao renomear arquivo.

## 8. Postman

| Aba | Quando roda |
|---|---|
| **Pre-request Script** | Antes do envio |
| **Tests** | Depois da resposta |

```javascript
pm.test("Status 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Total é zero", function () {
    const dados = pm.response.json();
    pm.expect(dados.total).to.eql(0);
});
```

| Postman | Python |
|---|---|
| `pm.test("nome", ...)` | `def test_nome():` |
| `pm.expect(veio).to.eql(esperado)` | `assert veio == esperado` |
| `pm.response.json()` | `json.loads(body)` |

**Antes de escrever:** qual status? Qual chave prova? Qual valor ela deve ter?

Em JavaScript, uma chave que não existe dá `undefined`. Em um dict do Python, dá `KeyError`.

## 9. Funções úteis

| Código | Resultado | Para quê |
|---|---|---|
| `"  oi ".strip()` | `"oi"` | Tira espaços das pontas. Cria uma **cópia** |
| `"a.b.png".rsplit(".", 1)` | `["a.b", "png"]` | Corta uma vez, a partir da direita |
| `any([False, True])` | `True` | **Algum** é verdadeiro? Para no primeiro |
| `all([False, True])` | `False` | **Todos** são verdadeiros? |

```python
proibidos = ["/", "?", "*"]
print(any(char in "foto?.png" for char in proibidos))  # True
```

Um teste com `"a/b"` só prova que a `/` é proibida. Para provar a lista inteira, use um caso por caractere, com `parametrize`.

## 10. Ambiente virtual

**`venv`:** uma pasta com um Python e pacotes só daquele projeto.

```bat
py -3.10 -m venv venv
venv\Scripts\activate
python -m pip install pytest==7.3.1
where python
```

- A primeira linha do `where python` deve terminar em `venv\Scripts\python.exe`.
- `ModuleNotFoundError` com o pacote instalado: provavelmente é o Python errado. Confira o interpretador do PyCharm.
- **Versões da prova:** Python 3.10 e pytest 7.3.1. A configuração fica em `pytest.ini`.

## 11. Base de Python em uma tabela

| Assunto | O essencial |
|---|---|
| `list` `[]` | Em ordem, pode mudar |
| `tuple` `()` | Em ordem, não muda |
| `set` `{1, 2}` | Sem repetidos e sem ordem garantida |
| `dict` `{"a": 1}` | Chave e valor |
| `==` × `is` | Mesmo valor × mesmo objeto. Use `is` com `None` |
| `for` × `while` | Percorre itens × repete enquanto for verdade |
| `break` × `continue` | Sai do laço × pula para a próxima volta |
| f-string | `f"Olá, {nome}"` |
| Fatiamento | `"Python"[0:3]` é `"Pyt"`: o fim não entra |
| `*args` × `**kwargs` | Argumentos em tupla × nomeados em dict |
| Classe × objeto | O molde × o que foi criado com ele |
| `self` × `cls` | O objeto × a classe (`@classmethod`) |
| `@staticmethod` | Não recebe nem `self` nem `cls` |
| Gerador (`yield`) | Entrega um valor por vez e economiza memória |
| Decorador (`@`) | Função que envolve outra para acrescentar algo |

## 12. Teste rápido

Responda em voz alta **antes** de abrir as respostas.

1. Qual a diferença entre `raise` e `return`?
2. Quando roda o `else` do `try`? E o `finally`?
3. Quem captura: a exception, o `except` ou o traceback?
4. O que cada modo faz: `r`, `w`, `a`, `x`?
5. Quais dois parâmetros vão no `open` de um CSV?
6. Quanto dá `bool("False")`?
7. O que acontece se o `parametrize` receber `[]`?
8. 400 ou 422: quem recusou em cada um?
9. `loads` ou `load`: qual lê texto?

<details>
<summary>Respostas</summary>

1. `raise` lança um erro. `return` entrega um valor. Os dois encerram a função.
2. `else`: só sem erro. `finally`: sempre.
3. O `except`.
4. Lê. Apaga e escreve. Acrescenta no fim. Cria, e dá erro se já existir.
5. `newline=""` e `encoding="utf-8"`.
6. `True`: o texto não está vazio.
7. O teste é pulado, e nada é testado.
8. 400: o core, pela regra. 422: o schema, pelo formato.
9. `loads`, com **s** de *string*.

</details>

## 13. Onde está o detalhe

| Seção | Documento |
|---|---|
| 1 | `Dia01/Erros e excecoes em Python.md` |
| 2 | `Dia02/Introdução.md` e `Dia02/Lendo erros do pytest.md` |
| 3 | `Dia03/parametrize.md` |
| 4 | `Conclusão/docs/manipulação de arquivos/manipulação de arquivos.md` |
| 5 | `Dia03/Contéudo.md` e `Dia03/Resumo do dia 03.md` |
| 6 | `Dia03/JSON em Python.md` |
| 7 | `Dia01/Mapa da API MockCloudDrive.md` e `Dia01/Processo de aprendizado.md` |
| 8 | `Dia02/Postman/JavaScript no Postman.md` |
| 9 | `Dia01/Funcao any em Python.md` |
| 10 | `Dia01/Ambiente virtual no PyCharm.md` |
| 11 | Pastas `Python com DIO - Básico`, `Estrutura de Dados`, `POO em Python` e `Conclusão` |

As pastas `Dia01`, `Dia02` e `Dia03` ficam dentro de `Rumo ao Ouro`.
