# Geradores em Python

Este guia explica o que é um gerador e o que o `yield` faz passo a passo, e mostra como um gerador substitui uma classe iteradora inteira. A aplicação prática é o consumo de uma API paginada, com testes que provam a execução preguiçosa e cobrem a paginação, incluindo um defeito comum.

## Sumário

1. [O que é um gerador](#1-o-que-é-um-gerador)
2. [O que o yield faz, passo a passo](#2-o-que-o-yield-faz-passo-a-passo)
3. [Gerador × classe iteradora](#3-gerador--classe-iteradora)
4. [Expressão geradora](#4-expressão-geradora)
5. [Código: fundamentos com assert](#5-código-fundamentos-com-assert)
6. [Aplicação: API paginada](#6-aplicação-api-paginada)
7. [Correção das anotações e revisão do código](#7-correção-das-anotações-e-revisão-do-código)
8. [Comparação com Java](#8-comparação-com-java)
9. [Tabela-resumo](#9-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Cada arquivo lista o significado dos seus marcadores no cabeçalho.
>
> **Pré-requisito:** o guia [Iteradores](../iteradores-python/iteradores.md) (`__iter__`, `__next__`, `StopIteration`, esgotamento).

---

## 1. O que é um gerador

**Gerador** (*generator*) é um **iterador criado por uma função** que usa `yield`. Em vez de montar todos os valores e devolver uma lista, a função **entrega um valor por vez** e **pausa**, guardando suas variáveis locais. No próximo pedido, ela continua exatamente de onde parou.

Dois termos que costumam se confundir:

| Termo | O que é | Exemplo |
|---|---|---|
| **Função geradora** | O `def` que contém `yield` | `def contar_ate(limite): ... yield numero` |
| **Objeto gerador** | O que a função geradora devolve quando é chamada. É um iterador | `gerador = contar_ate(3)` |

**Exemplo cotidiano:** uma máquina de café expresso que faz uma xícara por vez, quando alguém aperta o botão. Ela não prepara 100 cafés de manhã para deixar esfriando. Entre um café e outro, a máquina fica parada, mas lembra a configuração: quantos já fez e qual café está selecionado. Quando acaba o café em grão, avisa que terminou.

| Máquina de café | Gerador |
|---|---|
| Apertar o botão | `next(gerador)` |
| Servir uma xícara e parar | `yield valor` |
| Lembrar a configuração entre um café e outro | Variáveis locais preservadas durante a pausa |
| Acabou o café em grão | Fim da função → `StopIteration` |

---

## 2. O que o yield faz, passo a passo

```python
def contar_ate(limite):
    print("início")
    numero = 1
    while numero <= limite:
        print(f"antes do yield {numero}")
        yield numero
        print(f"depois do yield {numero}")
        numero += 1
    print("fim")
```

Linha do tempo com `gerador = contar_ate(2)`:

| Ação | O que executa | Impresso | Valor entregue |
|---|---|---|---|
| `gerador = contar_ate(2)` | **Nada** do corpo. Só cria o objeto gerador | — | — |
| `next(gerador)` | Do início até o 1º `yield`, e pausa | `início`, `antes do yield 1` | `1` |
| `next(gerador)` | Da linha **depois** do `yield` até o próximo `yield` | `depois do yield 1`, `antes do yield 2` | `2` |
| `next(gerador)` | Continua, sai do `while`, chega ao fim da função | `depois do yield 2`, `fim` | `StopIteration` |

### 2.1 `return` × `yield`

| | `return` | `yield` |
|---|---|---|
| Quantas vezes entrega | Uma, e a função termina | Várias, uma por `next()` |
| Variáveis locais | Descartadas | Preservadas durante a pausa |
| A chamada da função devolve | O valor | Um objeto gerador, sem executar o corpo |
| Fim | Na linha do `return` | Ao chegar ao fim da função (ou num `return`), com `StopIteration` |

### 2.2 `yield from`

`yield from iteravel` entrega cada item de outro iterável, um por vez. É um atalho para:

```python
for item in iteravel:
    yield item
```

---

## 3. Gerador × classe iteradora

No guia de iteradores, a massa de teste `UsuariosDeTeste` precisou de uma classe com `__init__`, `__iter__`, `__next__`, um contador e o `raise StopIteration`. Como gerador:

```python
def usuarios_de_teste(quantidade=None):
    contador = itertools.count(1) if quantidade is None else range(1, quantidade + 1)
    for n in contador:
        yield {"login": f"usuario_{n:04d}", "idade": 18 + (n * 7) % 63}
```

| Responsabilidade | Classe iteradora | Gerador |
|---|---|---|
| Guardar a posição | `self.gerados` | Variável local `n`, preservada pela pausa |
| `__iter__` e `__next__` | Escritos à mão | Criados automaticamente |
| Sinalizar o fim | `raise StopIteration` | Automático, ao terminar a função |
| Tamanho do código | ~15 linhas | 3 linhas de corpo |
| Quando preferir | Quando o objeto precisa de outros métodos ou atributos (ex.: `reiniciar()`, `total`) | Na maioria dos casos de "produzir valores um por vez" |

`itertools.count(1)` gera 1, 2, 3… sem fim (iterador infinito), e `range` gera uma quantidade fixa.

---

## 4. Expressão geradora

Assim como existe a *list comprehension* `[...]`, existe a **expressão geradora** `(...)`:

| Sintaxe | Resultado | Memória (1 milhão de quadrados, Python 3.13) |
|---|---|---|
| `[n * n for n in range(1_000_000)]` | Lista: cria todos os itens **agora** | 8.448.728 bytes |
| `(n * n for n in range(1_000_000))` | Gerador: cria cada item **quando pedido** | 200 bytes |

Quando a expressão geradora é o único argumento de uma função, os parênteses extras podem ser omitidos: `sum(n * n for n in range(10))`.

Use a lista quando precisar percorrer mais de uma vez, acessar por índice (`[0]`) ou saber o tamanho (`len`). Use o gerador para percorrer uma única vez, principalmente sequências grandes ou infinitas.

---

## 5. Código: fundamentos com assert

Arquivo: [`gerador-basico.py`](gerador-basico.py)

```python
# Geradores: funções com yield que produzem valores sob demanda.
# Marcadores de tema nos comentários:
#   [1] função geradora: chamar NÃO executa o corpo, devolve um objeto gerador
#   [2] yield pausa a função e entrega um valor; next() retoma de onde parou
#   [3] gerador é um iterador: esgota e não volta ao início
#   [4] expressão geradora (x for x in ...) x list comprehension [x for x in ...]
#   [5] mesmo iterador do guia anterior, reescrito como gerador
import inspect
import io
import itertools
import sys
from contextlib import redirect_stdout


# [1] Qualquer def que contenha yield vira uma função geradora
def contar_ate(limite):
    print("início")
    numero = 1
    while numero <= limite:
        print(f"antes do yield {numero}")
        yield numero  # [2] entrega numero e PAUSA aqui, guardando as variáveis locais
        print(f"depois do yield {numero}")  # [2] roda só no próximo next()
        numero += 1
    print("fim")  # depois disto o Python lança StopIteration sozinho


# Exemplo da aula da DIO: dobra cada número
def meu_gerador(numeros):
    for numero in numeros:
        yield numero * 2


# [5] O UsuariosDeTeste do guia de iteradores (classe + __iter__ + __next__ + contador)
#     vira uma função de 4 linhas: o estado fica nas variáveis locais
def usuarios_de_teste(quantidade=None):
    contador = itertools.count(1) if quantidade is None else range(1, quantidade + 1)
    for n in contador:
        yield {"login": f"usuario_{n:04d}", "idade": 18 + (n * 7) % 63}


# ---------------------------- Uso ----------------------------

for i in meu_gerador([1, 2, 3]):
    print(i)

# --------------------------- Testes --------------------------

# [1] Chamar a função NÃO imprime "início": só cria o gerador
saida = io.StringIO()
with redirect_stdout(saida):
    gerador = contar_ate(2)
assert saida.getvalue() == ""
assert inspect.isgeneratorfunction(contar_ate)
assert inspect.isgenerator(gerador)

# [2] Cada next() roda o corpo até o próximo yield (e pausa)
saida = io.StringIO()
with redirect_stdout(saida):
    assert next(gerador) == 1
assert saida.getvalue().splitlines() == ["início", "antes do yield 1"]

saida = io.StringIO()
with redirect_stdout(saida):
    assert next(gerador) == 2
assert saida.getvalue().splitlines() == ["depois do yield 1", "antes do yield 2"]

# [3] Ao chegar ao fim da função, next() lança StopIteration
saida = io.StringIO()
with redirect_stdout(saida):
    try:
        next(gerador)
        raise AssertionError("deveria ter lançado StopIteration")
    except StopIteration:
        pass
assert saida.getvalue().splitlines() == ["depois do yield 2", "fim"]

# [3] Gerador é iterador: tem __iter__ e __next__, e se esgota
assert iter(gerador) is gerador and hasattr(gerador, "__next__")
dobro = meu_gerador([1, 2, 3])
assert list(dobro) == [2, 4, 6]
assert list(dobro) == []  # esgotado
assert list(meu_gerador([1, 2, 3])) == [2, 4, 6]  # chamar de novo cria outro gerador

# [4] Expressão geradora: parênteses no lugar de colchetes
quadrados_lista = [n * n for n in range(1_000_000)]  # cria 1 milhão de itens agora
quadrados_gerador = (n * n for n in range(1_000_000))  # não cria nenhum ainda
assert sys.getsizeof(quadrados_gerador) < 1_000  # tamanho fixo, poucos bytes
assert sys.getsizeof(quadrados_lista) > 8_000_000
assert sum(quadrados_gerador) == sum(quadrados_lista)  # mesmo resultado
del quadrados_lista

# [5] Mesmos dados do iterador em classe do guia anterior
assert list(usuarios_de_teste(2)) == [
    {"login": "usuario_0001", "idade": 25},
    {"login": "usuario_0002", "idade": 32},
]
primeiros_3 = list(itertools.islice(usuarios_de_teste(), 3))  # infinito + islice
assert primeiros_3[-1]["login"] == "usuario_0003"

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
2
4
6
Todos os asserts passaram.
```

**Técnica de teste usada:** `redirect_stdout` captura o que foi impresso, o que permite provar com `assert` em que momento cada linha da função executou.

---

## 6. Aplicação: API paginada

### 6.1 O problema

APIs costumam devolver listas grandes em **páginas** (por exemplo, 50 produtos por página) para não enviar tudo de uma vez. Quem consome a API precisa:

1. buscar uma página;
2. entregar os produtos dela;
3. verificar se existe próxima página;
4. repetir até acabar, com um limite de segurança.

O gerador encaixa nisso: quem usa a função escreve um `for produto in ...` simples e não precisa saber nada sobre páginas. Além disso, a próxima página só é buscada **quando os produtos da atual acabam**.

**Exemplo cotidiano:** um cardápio de restaurante com várias páginas. Você lê prato por prato e só vira a página quando terminou a atual. Se escolher o prato na página 1, nunca abre as outras.

### 6.2 Código

Arquivo: [`fetch-products-paginacao.py`](fetch-products-paginacao.py)

```python
# Gerador que consome uma API paginada, entregando um produto por vez.
# Marcadores de tema nos comentários:
#   [1] injeção de dependência: get_json pode ser trocado por um falso nos testes
#   [2] paginação: buscar página, entregar produtos, decidir se há próxima
#   [3] execução preguiçosa: só busca a próxima página quando os produtos acabam
#   [4] limite de segurança max_pages
from collections.abc import Callable, Iterator
from itertools import islice
from typing import Any
from unittest.mock import MagicMock, patch

Json = dict[str, Any]  # apelido de tipo (type alias) para deixar as assinaturas legíveis


# [1] Implementação real, usada quando nenhum get_json é passado.
#     O import fica aqui dentro: os testes rodam mesmo sem o pacote requests instalado.
def _get_json_http(url: str) -> Json:
    import requests

    resp = requests.get(url, timeout=10)  # timeout evita travar para sempre
    resp.raise_for_status()  # status 4xx/5xx vira exceção (HTTPError)
    return resp.json()


def fetch_products(
    api_url: str,
    max_pages: int = 100,
    get_json: Callable[[str], Json] | None = None,
) -> Iterator[Json]:
    get_json = get_json or _get_json_http  # [1]

    page = 1
    while page <= max_pages:  # [4] nunca passa do limite, mesmo se a API errar
        data = get_json(f"{api_url}?page={page}")  # [2] [3] 1 requisição por página
        # [2] yield from entrega cada produto da lista, um por vez
        yield from data.get("products", [])

        # [2] Para se next_page não existir OU vier vazio/nulo (None, 0, "")
        if not data.get("next_page"):
            break
        page += 1


# ------------------- Dados falsos para testes -------------------

URL = "http://api.example.com/products"

paginas_fake = {
    f"{URL}?page=1": {
        "products": [{"id": 1, "name": "Mouse"}, {"id": 2, "name": "Teclado"}],
        "next_page": 2,
    },
    f"{URL}?page=2": {
        "products": [{"id": 3, "name": "Monitor"}],
    },
}


class ApiFalsa:
    """get_json falso que também registra quais URLs foram pedidas (spy)."""

    def __init__(self, paginas):
        self.paginas = paginas
        self.urls_pedidas = []

    def __call__(self, url):  # permite usar o objeto como função: api(url)
        self.urls_pedidas.append(url)
        return self.paginas[url]


# ---------------------------- Uso ----------------------------

for produto in fetch_products(URL, max_pages=5, get_json=ApiFalsa(paginas_fake)):
    print(produto["id"], produto["name"])

# --------------------------- Testes --------------------------

# [2] Testes originais: percorre todas as páginas
gerador = fetch_products(URL, max_pages=5, get_json=lambda url: paginas_fake[url])
nomes = [item["name"] for item in gerador]
assert nomes == ["Mouse", "Teclado", "Monitor"]

# [4] Testes originais: max_pages=1 para na primeira página
parcial = list(fetch_products(URL, max_pages=1, get_json=lambda url: paginas_fake[url]))
assert len(parcial) == 2
assert parcial[0]["id"] == 1

# [3] Criar o gerador NÃO faz nenhuma requisição
api = ApiFalsa(paginas_fake)
gerador = fetch_products(URL, get_json=api)
assert api.urls_pedidas == []

# [3] Consumir só 2 produtos busca só a página 1
assert [p["id"] for p in islice(gerador, 2)] == [1, 2]
assert api.urls_pedidas == [f"{URL}?page=1"]

# [3] O 3º produto obriga a buscar a página 2
assert next(gerador)["id"] == 3
assert len(api.urls_pedidas) == 2

# [2] Correção: "next_page": null (None) na última página encerra a paginação
pagina_com_nulo = {f"{URL}?page=1": {"products": [{"id": 9}], "next_page": None}}
api = ApiFalsa(pagina_com_nulo)
assert [p["id"] for p in fetch_products(URL, get_json=api)] == [9]
assert len(api.urls_pedidas) == 1  # a versão original tentaria buscar a página 2

# [2] Página sem a chave "products" não quebra: entrega nada e segue a regra de parada
api = ApiFalsa({f"{URL}?page=1": {"next_page": None}})
assert list(fetch_products(URL, get_json=api)) == []

# [4] API que sempre diz "tem próxima": max_pages impede o laço infinito
infinita = {f"{URL}?page={n}": {"products": [{"id": n}], "next_page": n + 1} for n in range(1, 10)}
api = ApiFalsa(infinita)
assert len(list(fetch_products(URL, max_pages=3, get_json=api))) == 3
assert len(api.urls_pedidas) == 3

# Gerador esgota: a segunda passada vem vazia
gerador = fetch_products(URL, get_json=ApiFalsa(paginas_fake))
assert len(list(gerador)) == 3
assert list(gerador) == []


# Erro da API aparece no momento do consumo, não na criação do gerador
def api_fora_do_ar(url):
    raise ConnectionError("serviço indisponível")


gerador = fetch_products(URL, get_json=api_fora_do_ar)  # nenhum erro ainda
try:
    next(gerador)
    raise AssertionError("deveria ter lançado ConnectionError")
except ConnectionError:
    pass

# [1] Caminho real (_get_json_http) testado sem rede: patch troca requests.get por um falso
try:
    import requests  # noqa: F401  (só para saber se o pacote existe)
except ImportError:
    print("requests não instalado: teste do caminho HTTP pulado (pip install requests)")
else:
    resposta_falsa = MagicMock()
    resposta_falsa.json.return_value = {"products": [{"id": 7}]}
    with patch("requests.get", return_value=resposta_falsa) as get_falso:
        assert list(fetch_products(URL)) == [{"id": 7}]
    get_falso.assert_called_once_with(f"{URL}?page=1", timeout=10)
    resposta_falsa.raise_for_status.assert_called_once()

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
1 Mouse
2 Teclado
3 Monitor
Todos os asserts passaram.
```

Sem o pacote `requests` instalado, aparece também a linha `requests não instalado: teste do caminho HTTP pulado (pip install requests)`, e os demais testes rodam normalmente.

### 6.3 Explicação

| Trecho | Marcador | O que faz |
|---|---|---|
| Parâmetro `get_json` | [1] | **Injeção de dependência**: a função recebe de fora "como buscar o JSON". Em produção usa HTTP real e, nos testes, um dicionário falso, sem internet |
| `_get_json_http` | [1] | Implementação real. O `_` no início indica "uso interno do módulo" |
| `get_json or _get_json_http` | [1] | Se não veio `get_json` (`None`), usa a implementação real |
| `while page <= max_pages` | [4] | Limite de segurança contra API com defeito que sempre responde "tem próxima" |
| `yield from data.get("products", [])` | [2] | Entrega os produtos um a um. `.get(..., [])` evita `KeyError` se a chave faltar |
| `if not data.get("next_page"): break` | [2] | Para quando a chave falta **ou** quando vem `None`, `0` ou `""` |
| `ApiFalsa` com `__call__` | — | Objeto que funciona como função e registra as URLs pedidas. Em testes, isso se chama *spy* (espião) |
| `patch("requests.get", ...)` | [1] | Troca `requests.get` por um falso só dentro do `with`. Testa o caminho HTTP sem rede |
| `MagicMock` | [1] | Objeto falso que aceita qualquer chamada e registra o que recebeu. `assert_called_once_with` confere os argumentos |

### 6.4 O que os testes provam

| Teste | Comportamento verificado |
|---|---|
| Os dois testes originais | Percorre todas as páginas e respeita `max_pages` |
| `urls_pedidas == []` após criar | **Execução preguiçosa**: nenhuma requisição antes do primeiro `next()` |
| `islice(gerador, 2)` → só a página 1 | Só busca a próxima página quando necessário |
| `"next_page": None` → 1 requisição | Correção do critério de parada (ver seção 7.2) |
| Página sem `"products"` | Robustez a resposta incompleta |
| API "infinita" + `max_pages=3` | Limite de segurança funciona |
| Segunda passada vazia | Gerador se esgota |
| `api_fora_do_ar` | O erro só aparece no consumo, e não na criação |
| `patch("requests.get")` | O caminho real usa `timeout=10` e chama `raise_for_status()` |

---

## 7. Correção das anotações e revisão do código

### 7.1 Anotações

| Anotação original | Situação | Correção |
|---|---|---|
| "o gerador é um tipo de iterador" | ✅ Correto | Todo gerador é um iterador (tem `__iter__` e `__next__`) |
| "sem guardar essas informações dentro da memória" | ⚠️ Impreciso | Ele não guarda **todos os valores**. Guarda, sim, o **estado**: variáveis locais e o ponto onde pausou. É por isso que consegue continuar |
| "e retornam a palavra-chave `yield`" | ⚠️ Impreciso | Geradores **usam** `yield` para **entregar** valores. A função geradora, ao ser chamada, **retorna um objeto gerador**, sem executar o corpo |
| "usando uma única vez: quando gerado ele é esquecido" | ⚠️ Mistura duas ideias | (a) Cada valor, depois de entregue, não fica guardado no gerador. (b) O **gerador** só pode ser percorrido uma vez: depois de esgotado, vem vazio. Para percorrer de novo, chame a função outra vez |
| "pagínação", "a mais página" | Ortografia | paginação, "se há mais página" |
| "tratar o consumo da API com lista em Python" | ⚠️ Contrário à ideia | O objetivo do gerador é **não** montar uma lista. Quem consome usa um `for` comum, como se fosse uma lista, mas os itens chegam sob demanda. `list(gerador)` só deve ser usado quando realmente precisar de todos os itens de uma vez |

### 7.2 Código de `fetch_products`

O código original funcionou e os dois asserts passaram. Pontos revisados:

| # | Ponto | Tipo | Detalhe |
|---|---|---|---|
| 1 | `if "next_page" not in data: break` | 🐞 Defeito | Muitas APIs devolvem `"next_page": null` na última página. A chave existe, então o código continua pedindo páginas até `max_pages`. Teste: com `null` em todas as páginas e `max_pages=5`, foram feitas **5 requisições** em vez de 1. Correção: `if not data.get("next_page"): break` |
| 2 | `from typing import Dict, Iterator, Callable` | Atualização | `typing.Dict` é um *alias* obsoleto de `dict` desde o Python 3.9 (a própria documentação o descreve como *Deprecated alias to dict*). Atual: `dict[str, Any]` e `collections.abc.Iterator`/`Callable` |
| 3 | `def get_json(...)` dentro do `if`, reaproveitando o nome do parâmetro | Legibilidade | Funciona, mas redefine o parâmetro e confunde verificadores de tipo. Movido para a função `_get_json_http`, que também pode ser testada sozinha |
| 4 | `for product in ...: yield product` | Simplificação | Equivale a `yield from data.get("products", [])` |
| 5 | `Dict[str, Any]` repetido três vezes | Legibilidade | Apelido de tipo `Json = dict[str, Any]` |
| 6 | Testes | Acréscimo | Execução preguiçosa, `next_page` nulo, página sem `products`, laço infinito barrado por `max_pages`, esgotamento, erro da API e caminho HTTP com `patch` |

**Mantido do original, porque já estava certo:**
- a injeção de `get_json`, que é o que permite testar sem rede;
- o `import requests` dentro da função;
- o `timeout=10` e o `raise_for_status()`;
- o limite `max_pages`.

**Recomendação (não aplicada no código):** montar a URL com f-string (`f"{api_url}?page={page}"`) quebra se `api_url` já tiver parâmetros (`...?categoria=1` viraria `...?categoria=1?page=1`). Com `requests`, o mais seguro é `requests.get(api_url, params={"page": page}, timeout=10)`, que monta a URL corretamente. Isso mudaria a assinatura de `get_json`, por isso ficou só como recomendação.

### 7.3 Ponto de atenção em testes: o erro "atrasado"

Como o corpo só executa no primeiro `next()`, **erros também só aparecem no consumo**:

```python
gerador = fetch_products(URL, get_json=api_fora_do_ar)  # não lança nada aqui
next(gerador)                                            # ConnectionError aqui
```

Um teste do tipo "chamar a função e esperar exceção" **não** pega o erro se não consumir o gerador. Use `next(...)` ou `list(...)` dentro do `try`, ou dentro do `pytest.raises`.

---

## 8. Comparação com Java

| Tema | Python | Java |
|---|---|---|
| Produzir valores sob demanda | Função com `yield` | Não existe gerador nativo. É preciso implementar `Iterator<T>` à mão (`hasNext()`/`next()`) ou usar `Stream` |
| Palavra `yield` | Entrega um valor e pausa a função | Existe desde o Java 14 com **outro significado**: devolver o valor de um bloco dentro de uma expressão `switch`. Não pausa nada |
| Sequência preguiçosa | Gerador, expressão geradora | `Stream.iterate(...)`, `Stream.generate(...)`. As operações intermediárias de `Stream` são preguiçosas |
| Pegar só N itens | `itertools.islice(gen, n)` | `stream.limit(n)` |
| Consumir uma vez | Gerador se esgota | `Stream` também: reutilizar lança `IllegalStateException` |
| Paginação de API | Gerador com `yield from` | `Iterator` próprio ou `Spliterator` + `StreamSupport.stream(...)` |
| Testar sem rede | `unittest.mock.patch`, `MagicMock` | Mockito (`when(...).thenReturn(...)`) |

---

## 9. Tabela-resumo

| Conceito | Definição curta | Em Python |
|---|---|---|
| Função geradora | `def` que contém `yield` | `def f(): yield 1` |
| Objeto gerador | Iterador devolvido ao chamar a função geradora | `g = f()` |
| `yield` | Entrega um valor e pausa, preservando as variáveis locais | `yield produto` |
| `yield from` | Entrega cada item de outro iterável | `yield from lista` |
| Execução preguiçosa | Corpo só roda no primeiro `next()` | Criar o gerador não executa nada |
| Esgotamento | Gerador só pode ser percorrido uma vez | Para recomeçar, chamar a função de novo |
| Expressão geradora | Versão preguiçosa da *list comprehension* | `(x * 2 for x in dados)` |
| Paginação | Buscar a página só quando a atual acabar | `while` + `yield from` + critério de parada |
| Injeção de dependência | Receber "como fazer" por parâmetro para testar com um falso | `get_json=lambda url: ...` |
| `patch` / `MagicMock` | Trocar uma dependência por um falso durante o teste | `with patch("requests.get", ...)` |

---

## Fontes

- Glossário oficial do Python, verbetes *generator* e *generator iterator* (português): <https://docs.python.org/pt-br/3/glossary.html#term-generator>
- Referência da expressão `yield` (português): <https://docs.python.org/pt-br/3/reference/expressions.html#yield-expressions>
- `typing.Dict` como alias obsoleto (português): <https://docs.python.org/pt-br/3/library/typing.html#typing.Dict>
- `unittest.mock` (português): <https://docs.python.org/pt-br/3/library/unittest.mock.html>
- Repositório de aulas da DIO, módulo "03 - Decoradores, Iteradores e Geradores", aula 7: <https://github.com/digitalinnovationone/trilha-python-dio>