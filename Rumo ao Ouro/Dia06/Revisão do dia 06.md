# Revisão do Dia 06: o que lembrar antes do ApiClient

> **Tema do dia (Notion):** *Wrapper de requisições (ApiClient)*. O objetivo é criar a **sua** classe `ApiClient`, que centraliza todas as chamadas HTTP e vai com você para a prova.
> **Por que vale ponto:** a ficha da D1 dá ponto por "wrapper reutilizável". `requests.post` espalhado pelos testes perde esse ponto. O fim do `conftest.py` do D1 avisa: *"encapsulate them in a reusable wrapper class or method"*.
> Este é um **resumo para revisar**, montado com o que você já estudou. O detalhe de cada assunto está nos documentos da tabela no fim.
> Os exemplos de código foram rodados com requests 2.32.5 (a versão da prova) num servidor local de teste.

## 1. Classes: o mínimo

| Peça | O que é | Lembrete |
|---|---|---|
| `class Nome:` | O molde | Nome em PascalCase |
| Objeto (instância) | O que é criado com o molde: `obj = Nome(...)` | Cada objeto guarda os próprios dados |
| `__init__(self, ...)` | Roda **sozinho** ao criar o objeto e preenche os atributos | Não usa `return` |
| `self` | O próprio objeto. `obj.metodo()` vira `Nome.metodo(obj)` | Sempre o 1º parâmetro do método |
| `self.x = ...` | Atributo **de instância**: um por objeto | Sem o `self.`, a variável morre quando o método termina |
| Atributo de classe | Definido no corpo da classe, fora dos métodos | Um só, compartilhado por todos os objetos |
| Método | Função dentro da classe, que recebe `self` | Usa os dados do objeto |
| `@staticmethod` | Método **sem** `self` | Helper que não precisa do objeto |

```python
class Contador:
    total_de_contadores = 0              # atributo de CLASSE: compartilhado

    def __init__(self, nome):            # roda em Contador("a")
        self.nome = nome                 # atributo de INSTÂNCIA
        self.valor = 0
        Contador.total_de_contadores += 1

    def somar(self, n=1):                # método: usa e muda o próprio objeto
        self.valor += n
        return self.valor


a = Contador("a")
b = Contador("b")
a.somar(); a.somar(5)
print(a.valor, b.valor, Contador.total_de_contadores)   # 6 0 2
```

⚠️ **O erro clássico do tutorial:** uma **lista** como atributo de classe é **compartilhada** por todos os objetos. Se um objeto der `append`, todos veem. Listas e dicts do objeto vão no `__init__`, com `self.lista = []`.

Detalhes, com saídas reais: `Dia04/Introdução.md`, seção 2.

---

## 2. requests: o que rever

O Notion pede três argumentos: `json=`, `params=` e `timeout`.

| Argumento | Para quê | Exemplo |
|---|---|---|
| `json=` | Corpo **JSON** (a API do D1 espera JSON) | `requests.post(url, json={"name": "docs"})` |
| `params=` | **Query string** (`?chave=valor`) | `requests.get(url, params={"q": "x"})` → `...?q=x` |
| `timeout=` | Quantos segundos esperar antes de desistir | `requests.get(url, timeout=5)` |
| `files=` + `data=` | Upload (form-data) | `files={"file": f}, data={"path": "/"}` |
| `headers=` | Cabeçalhos | `headers={"Authorization": "Bearer ..."}` |

**Ler a resposta:** `r.status_code` (número), `r.json()` (dict), `r.text` (texto), `r.content` (bytes).

**Os 3 níveis de um teste:** status → corpo → regra.

### `timeout`: por que sempre usar

📘 Sem `timeout`, o requests **espera para sempre** se o servidor travar, e o teste trava junto. Com `timeout`, ele desiste e lança uma exceção. Testado:

```text
requests.get(".../delay/3", timeout=1)   →  ReadTimeout  (é um requests.exceptions.Timeout)
requests.get("http://127.0.0.1:1/x")      →  ConnectionError  (servidor fora do ar)
```

💡 Na prova, um `ConnectionError` quase sempre significa que a API da porta 18600 não está no ar.

Detalhes: `Dia05/Introdução.md`.

---

## 3. As três ideias-chave do Notion

### 3.1 `requests.Session()`

Uma **sessão** é um objeto que guarda o que se repete entre chamadas:

- **reaproveita a conexão** com o servidor (fica mais rápido);
- guarda **headers** em comum, como o token, que vão em todas as chamadas;
- tem **um método que faz qualquer chamada**: `session.request(metodo, url, **kwargs)`.

```python
s = requests.Session()
s.headers.update({"Authorization": "Bearer abc"})       # vale para TODAS as chamadas desta sessão

s.get(url_headers, timeout=5)              # o servidor recebeu: 'Authorization': 'Bearer abc'
s.request("GET", url_get, params={"a": 1}) # .../get?a=1: o mesmo que s.get(...)
```

`s.get(...)`, `s.post(...)` e companhia são atalhos para `s.request("GET", ...)`, `s.request("POST", ...)` etc.

### 3.2 `**kwargs`: repassar argumentos sem listar um por um

`**kwargs` junta **todos os argumentos nomeados** que sobraram num dict. Escrito na chamada, o `**` faz o inverso e "abre" o dict em argumentos nomeados.

```python
def mostrar(**kwargs):
    print("kwargs =", kwargs)

mostrar(json={"a": 1}, params={"q": "x"}, timeout=5)
# kwargs = {'json': {'a': 1}, 'params': {'q': 'x'}, 'timeout': 5}
```

Repassando para o requests:

```python
def chamar(metodo, caminho, **kwargs):                       # [1] recolhe json=, params=, files=...
    return requests.request(metodo, BASE + caminho, **kwargs)  # [1] devolve tudo como veio

chamar("POST", "/post", json={"name": "docs"}, timeout=5)    # 200, json = {'name': 'docs'}
chamar("GET", "/get", params={"q": "x"})                     # .../get?q=x
```

Por isso **uma função só** serve para JSON, query e upload: quem decide o tipo é o argumento passado.

| Sintaxe | Junta em | Você já viu em |
|---|---|---|
| `*args` | tupla (argumentos por posição) | `FruitSalad(*fruit_bowl)`, Dia 04 |
| `**kwargs` | dict (argumentos nomeados) | `AdminApiClient(base_url, **admin_credentials)`, Dia 04 |

### 3.3 Fixture com `scope="session"`

O cliente é **caro e não muda** (URL, conexão, token), então é criado **uma vez** para todos os testes. É a mesma ideia do `api_server` e do `base_url` do `conftest.py` do D1.

| Lembrete | Onde revisar |
|---|---|
| Fixture pedindo fixture: o cliente pode pedir `base_url` | `Dia04/Introdução.md`, seção 6 |
| `session` vive a execução inteira; `function` vive um teste | Seção 11 |
| Escopo maior não pede escopo menor (`ScopeMismatch`) | Seção 11 |
| `yield` para fechar a sessão (`.close()`) no teardown | Seção 13 |
| O `conftest.py` deixa a fixture visível sem `import` | Seção 2.8 |

---

## 4. Antes de escrever: o desenho no papel

A prática guiada do Notion pede para desenhar antes de codar. Responda estas perguntas; elas são o esqueleto da sua classe:

1. **O que todo objeto precisa guardar?** (o que vai no `__init__`, com `self.`)
2. **Quais parâmetros toda chamada tem?** O Notion já adianta: método e caminho são obrigatórios, e o resto é opcional.
3. **Onde entram `json=`, `params=` e `files=`?** (dica: seção 3.2)
4. **O que vem pronto do `conftest.py`** e pode ser recebido em vez de escrito à mão? (dica: uma fixture `session`)
5. **Qual rota testa o esqueleto?** O Notion indica o **`/health`**: a mesma rota que o `conftest.py` usa para saber se o servidor está no ar.

💬 Deixei de propósito **sem** a classe pronta: montar o `ApiClient` é o exercício do dia. Quando terminar, me mande o código, e eu reviso.

---

## 5. Teste rápido

1. Qual a diferença entre um atributo de classe e um de instância?
2. Por que uma lista não deve ser atributo de classe?
3. O que acontece com um `requests.get` sem `timeout` num servidor travado?
4. Qual o ganho do `Session` em relação a chamar `requests.get` direto?
5. O que é `session.request("POST", url, json={...})`?
6. O que a função recebe em `**kwargs` quando você chama `f(json={...}, timeout=5)`?
7. Por que o cliente da API combina com `scope="session"`?

<details>
<summary>Respostas</summary>

1. O de classe é um só, compartilhado por todos os objetos. O de instância (`self.x`) é um por objeto.
2. Porque todos os objetos mexeriam na **mesma** lista. Ela vai no `__init__`.
3. Ele espera para sempre, e o teste trava. Com `timeout`, sai um `Timeout`.
4. Reaproveita a conexão e guarda headers em comum, como o token.
5. A forma genérica do `session.post(url, json={...})`.
6. O dict `{"json": {...}, "timeout": 5}`.
7. Porque é caro de criar e não muda entre os testes. Criado uma vez, serve para todos.

</details>

---

## 6. Onde está o detalhe

| Assunto | Documento |
|---|---|
| Classes, `self`, `__init__`, `@staticmethod`, `class TestAlgo` | `Rumo ao Ouro/Dia04/Introdução.md` (seção 2) e a pasta `POO em Python` |
| Fixtures, escopos, `yield`, `conftest.py` | `Rumo ao Ouro/Dia04/Introdução.md` |
| requests: `json=`, `params=`, `files=`, status, `.json()` | `Rumo ao Ouro/Dia05/Introdução.md` |
| `*args` e `**kwargs`, `self` × `cls` | `Rumo ao Ouro/Remember - Rumo ao Ouro.md` (seção 11) |
| 400 × 422 | `Remember - Rumo ao Ouro.md` e `Dia05/Introdução.md` (seção 12) |

**Fontes:** [Python: Classes (tutorial oficial, pt-br)](https://docs.python.org/pt-br/3/tutorial/classes.html) · [Requests: Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) · página do Dia 06 no Notion (objetivo, ideias-chave e prática guiada).
