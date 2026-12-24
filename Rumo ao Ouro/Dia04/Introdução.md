# Dia 04: classes, `yield`, fixtures, `conftest.py` e arquivos temporários

> **Ambiente da prova:** Python 3.10 e pytest 7.3.1, mais `requests` 2.32.5, `allure-pytest` 2.11.1 e Selenium 4.19 (Lista de Infraestrutura).
> **Todo o código deste documento foi executado nessas versões.** As saídas são reais; só encurtei cabeçalhos e caminhos onde aparece "(encurtado)".
> A documentação que você leu é a do **pytest 9**. Onde ela é diferente da prova, aparece um ⚠️.
> O que **não** cai na prova foi para o arquivo **`Fora da prova - fixtures.md`**, nesta mesma pasta.

## Legenda

| Marca | Significado |
|---|---|
| ✏️ **Sua anotação** | O seu texto. Só corrigi a digitação, e a lista está na [seção 23](#23-correções-feitas-no-seu-texto) |
| 🔧 **Correção** | Algo no seu texto que estava errado e foi corrigido |
| 📘 **Fato** | Está na documentação ou foi medido rodando o código |
| 💡 **Recomendação** | O que eu faria. Dá para fazer de outro jeito |
| 💬 **Opinião técnica** | Uma avaliação minha |
| ⚠️ | Pegadinha, ou diferença entre a documentação nova e a prova |

**Comentários `# [n]`:** segui o seu padrão. O mesmo número liga as linhas do mesmo assunto, mesmo que estejam longe uma da outra no arquivo.

**Comparações:** quando há uma versão manual e uma automatizada, as duas ficam lado a lado, a manual à esquerda.

## Como rodar os exemplos

No terminal do PyCharm, com o venv ativado: `python -m pytest <opções> arquivo.py`. Use sempre `python -m pytest`, e não só `pytest`, para garantir que é o pytest do venv. Esse foi o erro do `sqlalchemy` no Dia 03.

| Opção | O que faz | Por que usei aqui |
|---|---|---|
| `-q` | Saída curta (*quiet*) | Para mostrar só o essencial |
| `-v` | Uma linha por teste (*verbose*) | Para ver o nome e o id de cada teste |
| `-s` | Não captura o `print`: mostra na hora | Para ver a ordem real do setup e do teardown |
| `--setup-show` | Mostra cada `SETUP` e `TEARDOWN` de fixture. A letra indica o escopo: **F**unction, **C**lass, **M**odule, **S**ession | **A ferramenta mais útil de hoje** para entender fixtures |
| `--tb=line` / `short` / `no` | Tamanho do traceback: uma linha, curto, nenhum | Para encurtar as falhas |
| `--collect-only` | Só lista os testes encontrados, sem rodar | Para ver os ids gerados |
| `-k "texto"` | Roda só os testes cujo nome contém o texto | Para escolher um caso |

## Sumário

1. [Onde isso aparece na prova](#1-onde-isso-aparece-na-prova)
2. [Mínimo de conhecimento do dia](#2-mínimo-de-conhecimento-do-dia)
3. [Agrupar testes em uma classe](#3-agrupar-testes-em-uma-classe)
4. [Comparar float com pytest.approx](#4-comparar-float-com-pytestapprox)
5. [Fixture: o que é e como é pedida](#5-fixture-o-que-é-e-como-é-pedida)
6. [Fixture que pede outra fixture](#6-fixture-que-pede-outra-fixture)
7. [Fixtures são reutilizáveis](#7-fixtures-são-reutilizáveis)
8. [Pedir várias fixtures de uma vez](#8-pedir-várias-fixtures-de-uma-vez)
9. [Cache dentro do mesmo teste](#9-cache-dentro-do-mesmo-teste)
10. [Autouse: fixture que ninguém precisa pedir](#10-autouse-fixture-que-ninguém-precisa-pedir)
11. [Escopos](#11-escopos)
12. [scope module e a conexão SMTP](#12-scope-module-e-a-conexão-smtp)
13. [Teardown com yield](#13-teardown-com-yield)
14. [Teardown seguro](#14-teardown-seguro)
15. [Estrutura segura em 5 passos com Selenium](#15-estrutura-segura-em-5-passos-com-selenium)
16. [Várias verificações com segurança](#16-várias-verificações-com-segurança)
17. [O objeto request](#17-o-objeto-request)
18. [Fábrica como fixture](#18-fábrica-como-fixture)
19. [Fixtures parametrizadas](#19-fixtures-parametrizadas)
20. [Modularidade e agrupamento automático](#20-modularidade-e-agrupamento-automático)
21. [usefixtures](#21-usefixtures)
22. [Arquivos temporários: tmp_path e tmpdir](#22-arquivos-temporários-tmp_path-e-tmpdir)
23. [Correções feitas no seu texto](#23-correções-feitas-no-seu-texto)
24. [Lacunas para os próximos dias](#24-lacunas-para-os-próximos-dias)
25. [Teste rápido](#25-teste-rápido)
26. [Fontes](#26-fontes)

---

## 1. Onde isso aparece na prova

📘 **Fato.** O projeto D1 (`mock_cloud_drive/test`) usa quase tudo de hoje. Conferi direto nos arquivos:

| Conceito de hoje | Onde aparece no D1 |
|---|---|
| `class TestAlgo` sem herança | Nos 5 arquivos de teste: `class TestFileManagement:`, `class TestUploadDownload:` etc. |
| Método de teste com `self` | `def test_01_folder_create_and_name_validation(self, db, unique_name):` |
| Fixture pedida pelo nome do parâmetro | `db`, `unique_name`, `base_url`, `tmpdir`, `monkeypatch` |
| `conftest.py` | `test/conftest.py` define `api_server`, `base_url`, `db_engine`, `db` e `unique_name`. Nenhum teste importa esse arquivo |
| `scope="session"` | `api_server`, `base_url` e `db_engine`: sobem o servidor e recriam o banco **uma vez** por execução |
| `yield` com teardown | `api_server` desliga o servidor no fim. `db` fecha a sessão do banco depois de cada teste |
| Fixture que pede fixture | `base_url(api_server)` e `db(db_engine)` |
| Fábrica como fixture | `unique_name` devolve uma **função** que gera nomes únicos |
| `tmpdir` | `test_07`: *"Use the `tmpdir` fixture to create a normal non-empty file…"* |
| Escrever a sua própria fixture | `test_16`, `test_17` e `test_18`: *"TODO(competitor): define setup_escape_test() fixture/helper…"* |
| Classe com `__init__`, `self` e métodos | Fim do `conftest.py`: as chamadas com `requests` devem ficar *"in a reusable wrapper class or method"* |
| `monkeypatch` | `test_13`, `14`, `16`, `17` e `18`. ⚠️ Não está nas anotações de hoje (veja a [seção 24](#24-lacunas-para-os-próximos-dias)) |

💬 **Opinião técnica:** é por causa da última linha da tabela que `class`, `__init__`, `self` e `@staticmethod` estão no mínimo do dia. Na prova, você vai precisar escrever uma classe que guarda o `base_url` e tem um método para cada chamada da API.

---

## 2. Mínimo de conhecimento do dia

✏️ **Sua anotação:**
> Mínimo de conhecimento do dia: class, `__init__`, self, `@staticmethod` sem self, métodos, class TestAlgo sem herança, yield, conftest.py

### 2.1 Classe e objeto

📘 **Classe** é o molde. **Objeto**, ou **instância**, é o que foi criado com o molde.

Pense na física. "Partícula" é o conceito: toda partícula **tem** massa e velocidade, e **dá para calcular** a energia cinética de qualquer uma. "A bola de 0,45 kg a 10 m/s" é uma partícula de verdade, com os próprios valores. A classe descreve o que todas têm, e cada objeto guarda os próprios números.

```python
# particula.py
class Particula:                          # [1] o molde. Nome em PascalCase (cada palavra com maiúscula)
    G = 9.81                              # [2] atributo de CLASSE: um só, compartilhado por todos os objetos

    def __init__(self, nome, massa, velocidade):  # [3] roda sozinho quando um objeto é criado
        self.nome = nome                  # [4] atributos de INSTÂNCIA: cada objeto guarda os seus
        self.massa = massa                # [4]
        self.velocidade = velocidade      # [4]

    def energia_cinetica(self):           # [5] método de instância: recebe o próprio objeto em self
        return 0.5 * self.massa * self.velocidade ** 2   # [4] lê os atributos DESTE objeto

    def peso(self):                       # [5]
        return self.massa * Particula.G   # [4] + [2] usa um atributo de instância e um de classe

    @staticmethod
    def kmh_para_ms(kmh):                 # [6] método estático: NÃO recebe self, não lê o objeto
        return kmh / 3.6


if __name__ == "__main__":
    bola = Particula("bola", massa=0.45, velocidade=10)                         # [3] cria → __init__ roda
    carro = Particula("carro", massa=1000, velocidade=Particula.kmh_para_ms(72))  # [6] chamado pela classe
    print("bola.energia_cinetica()              =", bola.energia_cinetica())
    print("Particula.energia_cinetica(bola)     =", Particula.energia_cinetica(bola))
    print("carro.velocidade (m/s)               =", carro.velocidade)
    print("carro.energia_cinetica()             =", carro.energia_cinetica())
    print("bola.peso()                          =", bola.peso())
    print("type(bola)                           =", type(bola))
    print("bola is carro                        =", bola is carro)
```

Saída real:

```text
bola.energia_cinetica()              = 22.5
Particula.energia_cinetica(bola)     = 22.5
carro.velocidade (m/s)               = 20.0
carro.energia_cinetica()             = 200000.0
bola.peso()                          = 4.4145
type(bola)                           = <class '__main__.Particula'>
bola is carro                        = False
```

- `bola is carro` dá `False`: são **dois objetos diferentes**, feitos com o mesmo molde.
- `type(bola)` diz de qual classe o objeto veio.

### 2.2 `__init__`

📘 **Fato:**

- `__init__` é um método especial (*dunder*, de *double underscore*). O Python o chama **sozinho** quando você escreve `Particula(...)`.
- Ele não cria o objeto. O objeto já existe quando o `__init__` roda; o trabalho dele é **preencher** o objeto (*initialize*).
- Os argumentos de `Particula("bola", massa=0.45, velocidade=10)` vão para os parâmetros do `__init__`, **depois** do `self`.
- Ele precisa devolver `None`. Um `return 5` dentro do `__init__` dá erro:

```text
TypeError: __init__() should return None, not 'int'
```

⚠️ **Em classe de teste, não existe `__init__`.** Veja a [seção 2.6](#26-class-testalgo-sem-herança).

### 2.3 `self`

📘 **Fato:** `self` é **o próprio objeto** que chamou o método. Quando você escreve `bola.energia_cinetica()`, o Python executa `Particula.energia_cinetica(bola)`: ele passa a `bola` como primeiro argumento. Os dois prints da saída acima dão `22.5` por isso.

<table>
<tr>
<th>Manual: você passa o objeto</th>
<th>Automático: o Python passa por você</th>
</tr>
<tr>
<td>

```python
bola = Particula("bola", 0.45, 10)

# a classe chama a função,
# e o objeto vai explícito no 1º argumento
Particula.energia_cinetica(bola)
```

</td>
<td>

```python
bola = Particula("bola", 0.45, 10)

# o objeto chama o método,
# e o Python coloca a bola em self
bola.energia_cinetica()
```

</td>
</tr>
</table>

Os dois erros mais comuns, com a mensagem real:

| Erro | Mensagem | Por quê |
|---|---|---|
| Esquecer o `self` no `def falar():` | `TypeError: SemSelf.falar() takes 0 positional arguments but 1 was given` | O Python **sempre** passa o objeto. O método não tinha onde recebê-lo |
| Escrever `nome` em vez de `self.nome` | `NameError: name 'nome' is not defined` | `nome` era só um parâmetro do `__init__`, e morreu quando ele terminou. O que ficou guardado foi `self.nome` |

`self` não é palavra reservada, é só uma convenção. 💡 **Recomendação:** nunca use outro nome.

### 2.4 Métodos

📘 **Método** é uma função definida dentro da classe. Existem três tipos:

| Tipo | Decorador | 1º parâmetro | Quando usar |
|---|---|---|---|
| De instância | nenhum | `self` (o objeto) | Precisa dos dados **daquele** objeto. É o mais comum |
| Estático | `@staticmethod` | nenhum | Função ligada ao assunto da classe, mas que não lê o objeto nem a classe |
| De classe | `@classmethod` | `cls` (a classe) | Precisa da classe, não de um objeto. Raro em testes |

### 2.5 `@staticmethod` sem `self`

📘 **Fato:** `@staticmethod` é um **decorador**: uma linha com `@` que modifica a função logo abaixo. Ele diz ao Python: "não passe o objeto para esta função". Por isso, `kmh_para_ms(kmh)` não tem `self`. Dá para chamá-la pela classe (`Particula.kmh_para_ms(72)`) ou por um objeto (`bola.kmh_para_ms(72)`), com o mesmo resultado.

Em uma classe de teste, ele serve para **funções auxiliares** (*helpers*):

```python
class TestStatic:
    @staticmethod
    def _dobro(n):                       # [1] helper: não usa self. O "_" avisa que não é um teste
        return n * 2

    def test_usa_helper(self):
        assert self._dobro(2) == 4       # [1] chamado pelo objeto

    @staticmethod
    def test_estatico():                 # [2] o pytest também roda um teste estático
        assert TestStatic._dobro(3) == 6 # [1] chamado pela classe
```

```text
test_static.py::TestStatic::test_usa_helper PASSED
test_static.py::TestStatic::test_estatico PASSED
```

💬 **Opinião técnica:** no D1, o `_load_rename_rows()` fica **fora** da classe porque ele é chamado no `@pytest.mark.parametrize(...)`. Esse decorador roda quando o arquivo é carregado, e uma função solta no módulo é o jeito mais simples de estar disponível nessa hora. Use `@staticmethod` para os helpers que só os testes chamam.

### 2.6 `class TestAlgo` sem herança

**Herança** é quando uma classe é criada a partir de outra e recebe tudo o que a outra tem: `class Filha(Mae):`. O `unittest`, que vem com o Python, **exige** herança. O pytest **não** exige.

<table>
<tr>
<th>unittest: com herança</th>
<th>pytest: sem herança</th>
</tr>
<tr>
<td>

```python
import unittest


class TestComHeranca(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(0.5 + 0.5, 1)
```

</td>
<td>

```python
class TestSemHeranca:
    def test_soma(self):
        assert 0.5 + 0.5 == 1
```

</td>
</tr>
</table>

As duas passam no pytest. A da direita usa o `assert` puro, que é o padrão do D1.

📘 **Regras para o pytest encontrar uma classe de teste:**

1. O nome **começa com `Test`**. É o padrão da configuração `python_classes`.
2. Os métodos **começam com `test`**. É o padrão da configuração `python_functions`.
3. O arquivo se chama `test_*.py` ou `*_test.py`. É o padrão da configuração `python_files`.
4. A classe **não tem `__init__`**. Se tiver, o pytest pula a classe inteira e só avisa:

```text
collected 0 items
=============================== warnings summary ===============================
test_com_init.py:1
  PytestCollectionWarning: cannot collect test class 'TestComInit' because it has a __init__ constructor (from: test_com_init.py)
1 warning in 0.00s
```

⚠️ Repare: **0 testes**, e nenhuma falha vermelha. Seus testes simplesmente não rodam.

5. **Cada teste recebe um objeto novo da classe.** O que um teste guarda em `self` não chega ao próximo:

```python
class TestInstancia:
    def test_um(self):
        self.contador = 1                          # [1] guarda no objeto DESTE teste
        print(f"test_um: id(self) = {id(self)}")   # [2] id = "endereço" do objeto na memória
        assert self.contador == 1

    def test_dois(self):
        print(f"test_dois: id(self) = {id(self)}") # [2] id diferente: é outro objeto
        assert hasattr(self, "contador")           # [1] falha: este objeto nunca recebeu contador
```

```text
test_um: id(self) = 139655754477296
.test_dois: id(self) = 139655754477056
F
E       AssertionError: assert False
E        +  where False = hasattr(<test_instancia.TestInstancia object at 0x7f0423a2ee00>, 'contador')
```

💡 **Recomendação:** para os testes de uma classe compartilharem algo, use uma **fixture com `scope="class"`** ([seção 11](#11-escopos)), nunca um atributo em `self`. É também o que faz um teste não depender da ordem dos outros.

### 2.7 `yield`

📘 **Fato:** uma função com `yield` vira um **gerador** (*generator*). Chamar a função **não** roda o código: só devolve o gerador. Cada `next()` roda até o próximo `yield`, entrega o valor e **pausa** ali. Quando não há mais `yield`, o `next()` lança `StopIteration`.

```python
def contagem():
    print("  [gerador] começou")
    yield 1                                         # [1] pausa aqui e entrega 1
    print("  [gerador] voltou depois do 1º yield")  # [2] só roda no 2º next()
    yield 2
    print("  [gerador] terminou")                   # [3] roda no 3º next(), que então lança StopIteration

g = contagem()                       # não imprime nada: só cria o gerador
print("criei g:", g)
print("next 1 ->", next(g))          # [1]
print("next 2 ->", next(g))          # [2]
try:
    next(g)                          # [3]
except StopIteration:
    print("StopIteration: acabou")
```

```text
criei g: <generator object contagem at 0x7f56f5e85a80>
  [gerador] começou
next 1 -> 1
  [gerador] voltou depois do 1º yield
next 2 -> 2
  [gerador] terminou
StopIteration: acabou
```

**Por que isso importa hoje:** uma fixture com `yield` é um gerador. O pytest faz com ela exatamente o que o código da esquerda faz à mão:

<table>
<tr>
<th>Manual: você chama o next()</th>
<th>Automatizado: o pytest chama</th>
</tr>
<tr>
<td>

```python
def fixture_manual():
    print("  setup: cria recurso")
    yield "recurso"
    print("  teardown: apaga recurso")

gen = fixture_manual()
valor = next(gen)    # antes do teste
print("teste usando:", valor)
next(gen, None)      # depois do teste
```

</td>
<td>

```python
import pytest

@pytest.fixture
def recurso():
    print("  setup: cria recurso")
    yield "recurso"
    print("  teardown: apaga recurso")

def test_usa(recurso):
    print("teste usando:", recurso)
```

</td>
</tr>
</table>

Saída da esquerda (`python gerador.py`) e da direita (`python -m pytest -q -s`):

<table>
<tr>
<th>Manual</th>
<th>pytest</th>
</tr>
<tr>
<td>

```text
  setup: cria recurso
teste usando: recurso
  teardown: apaga recurso
```

</td>
<td>

```text
  setup: cria recurso
teste usando: recurso
.  teardown: apaga recurso

1 passed in 0.00s
```

</td>
</tr>
</table>

O `.` é o pytest marcando o teste como aprovado, antes de rodar o teardown. `next(gen, None)` significa "vá até o fim, e se acabar devolva `None` em vez de lançar `StopIteration`". O teardown é tudo o que vem **depois** do `yield`.

⚠️ **Fixture com dois `yield`** dá erro no teardown. Repare que o teste até passa:

```text
.E
_________________________ ERROR at teardown of test_x __________________________
fixture function has more than one 'yield':
1 passed, 1 error in 0.02s
```

### 2.8 `conftest.py`

📘 **Fato:**

- É um arquivo com **esse nome exato**. O pytest o carrega **sozinho**, antes dos testes.
- As fixtures dele ficam disponíveis para os testes **da mesma pasta e das subpastas**, sem `import`. 💡 Nunca escreva `import conftest`.
- Pode haver um `conftest.py` em cada pasta. Se dois definirem uma fixture com o mesmo nome, **vale o mais próximo do teste**. O de dentro pode até pedir o de fora.
- Ele também guarda *hooks*: funções com nomes especiais que mudam o comportamento do pytest, como `pytest_addoption`. Isso fica no outro arquivo.

Exemplo, com a saída real:

```text
test/
├── conftest.py          ← base_url e usuario ("admin")
├── api/
│   ├── conftest.py      ← usuario (sobrescreve: "api_" + usuario) e token
│   └── test_api.py      ← enxerga base_url, usuario (a de api/) e token
└── ui/
    └── test_ui.py       ← enxerga base_url e usuario (a de test/). NÃO enxerga token
```

```python
# test/api/conftest.py
import pytest

@pytest.fixture
def usuario(usuario):          # [1] mesmo nome: pede a "usuario" de fora (test/conftest.py)
    return "api_" + usuario    # [1] e devolve uma versão modificada só para a pasta api/

@pytest.fixture
def token():                   # [2] só existe para api/ e as subpastas dela
    return "abc123"
```

```text
  api: http://127.0.0.1:18600 api_admin abc123
.
  ui: http://127.0.0.1:18600 admin
.E
____________________ ERROR at setup of test_ui_nao_ve_token ____________________
  def test_ui_nao_ve_token(token):
E       fixture 'token' not found
>       available fixtures: base_url, capfd, caplog, capsys, monkeypatch, ..., tmp_path, tmp_path_factory, tmpdir, tmpdir_factory, usuario
>       use 'pytest --fixtures [testpath]' for help on them.
2 passed, 1 error in 0.01s
```

(encurtado: a lista `available fixtures` tinha mais nomes)

`fixture 'token' not found` é o erro de quando você pede uma fixture que **não está visível** dali. Ele também lista as fixtures visíveis: `capsys`, `monkeypatch`, `tmp_path` e `tmpdir` são **fixtures prontas** do pytest.

#### O `conftest.py` real do D1, comentado

Mostro só a parte das fixtures. Os `...` marcam trechos que encurtei.

```python
BASE_URL = os.environ.get("MOCK_CLOUD_DRIVE_URL", "http://127.0.0.1:18600")


@pytest.fixture(scope="session")        # [1] session: roda UMA vez na execução inteira
def api_server():
    started_server = None
    if not _service_alive():            # [2] se a API ainda não está no ar...
        ...                             # [2] ...sobe o uvicorn numa thread e espera o /health
        started_server = uvicorn.Server(config)
        ...
    yield BASE_URL                      # [3] SETUP termina aqui: os testes recebem a URL
    if started_server:                  # [3] TEARDOWN: só desliga o que ESTA fixture ligou
        started_server.should_exit = True


@pytest.fixture(scope="session")
def base_url(api_server):               # [4] fixture pedindo fixture: precisa do servidor no ar
    """Base URL of the running service."""
    return api_server                   # [4] repassa a URL. Os testes pedem "base_url"


@pytest.fixture(scope="session")
def db_engine():                        # [1] recria as tabelas do banco de teste UMA vez
    ...
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    ...
    yield engine                        # [3] não tem teardown: nada depois do yield


@pytest.fixture(scope="function")       # [5] function: uma sessão NOVA do banco para cada teste
def db(db_engine):                      # [4] pede o banco já criado
    session = TestingSessionLocal()
    try:
        yield session                   # [3] o teste usa a sessão
    finally:
        session.close()                 # [6] finally: fecha a sessão MESMO que o teste quebre


@pytest.fixture(scope="function")
def unique_name():                      # [7] fábrica: devolve uma FUNÇÃO, não um nome
    def _make(prefix: str = "res", suffix: str = "") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}{suffix}"
    return _make                        # [7] veja a seção 18
```

O `if started_server:` em [3] é um detalhe profissional. Se o servidor **já estava no ar** antes do pytest, a fixture não o desliga, porque não foi ela que o ligou.

---

## 3. Agrupar testes em uma classe

✏️ **Sua anotação:**
> Como funciona? Agrupar vários testes em uma **classe**. Depois de desenvolver vários testes, você pode querer agrupá-los em uma classe. O pytest facilita a criação de uma classe contendo mais de um teste.


```python
# test_class.py
class TestClass:                        # [1] começa com "Test", sem herança e sem __init__ (seção 2.6)
    def test_one(self):                 # [2] método de teste: começa com "test" e recebe self
        x = "this"
        assert "h" in x                 # [3] "h" está em "this" → passa

    def test_two(self):                 # [2]
        x = "hello"
        assert hasattr(x, "check")      # [4] hasattr = "o objeto tem um atributo com esse nome?"
                                        # [4] uma str não tem "check" → falha DE PROPÓSITO, para mostrar a saída
```

Saída real (`python -m pytest -q test_class.py`):

```text
.F                                                                       [100%]
=================================== FAILURES ===================================
______________________________ TestClass.test_two ______________________________

self = <test_class.TestClass object at 0x7ff7a102ab60>

    def test_two(self):
        x = "hello"
>       assert hasattr(x, "check")
E       AssertionError: assert False
E        +  where False = hasattr('hello', 'check')

test_class.py:9: AssertionError
=========================== short test summary info ============================
FAILED test_class.py::TestClass::test_two - AssertionError: assert False
1 failed, 1 passed in 0.02s
```

Como ler, de cima para baixo (o método completo está em `Dia02/Lendo erros do pytest.md`):

| Trecho | O que diz |
|---|---|
| `.F` | Um caractere por teste, na ordem: `.` passou (test_one), `F` falhou (test_two) |
| `TestClass.test_two` | O título da falha já mostra **classe.método** |
| `self = <test_class.TestClass object at 0x…>` | O objeto que o pytest criou **só para este teste** (seção 2.6). Ele aparece porque é um parâmetro do método |
| `>` | A linha que falhou |
| `E       AssertionError: assert False` | O `assert` recebeu `False` |
| `E        +  where False = hasattr('hello', 'check')` | **O pytest abriu a expressão:** mostra de onde veio o `False`. Isso vem da *assertion rewriting*, o pytest reescrevendo o `assert` para mostrar os valores do meio |
| `test_class.py:9` | Arquivo e linha |
| `FAILED test_class.py::TestClass::test_two` | O **node id** (identificador do teste): `arquivo::Classe::método`. Dá para rodar só ele com `python -m pytest "test_class.py::TestClass::test_two"` |

---

## 4. Comparar float com pytest.approx

✏️ **Sua anotação:**
> Use `pytest.approx()` para comparar valores de ponto flutuante que podem ter pequenos erros de arredondamento. Isso evita a necessidade de verificações manuais de tolerância ou do uso da função `math.isclose`, e funciona com escalares, listas e arrays NumPy.

### Por que `0.1 + 0.2` não é `0.3`

📘 **Fato:** o computador guarda o `float` em **binário**. Em binário, `0.1` é uma dízima infinita, do mesmo jeito que `1/3` vira `0,333…` em decimal. Como a memória é finita, o número é cortado, e sobra um erro minúsculo:

```python
>>> 0.1 + 0.2
0.30000000000000004
```

É a mesma ideia de uma **medição na física**: ninguém afirma que g vale exatamente 9,81; afirma que vale 9,81 ± uma margem. O `approx` coloca essa margem no `assert`.

### Sua pergunta: "precisa estar em arquivos separados para funcionar?"

**Não.** `pytest.approx` é só uma função do pacote `pytest`. Basta:

1. o arquivo se chamar `test_*.py`;
2. ter `import pytest` no topo.

Ele funciona no mesmo arquivo de qualquer outro teste. O que costuma ficar **separado** é o código testado (ex.: `particula.py`) e o arquivo de testes (`test_particula.py`). Isso é organização, não uma exigência do `approx`.

### Manual × automatizado

<table>
<tr>
<th>Manual: você escolhe e escreve a tolerância</th>
<th>Automatizado: pytest.approx</th>
</tr>
<tr>
<td>

```python
import math

def test_manual():
    resultado = 0.1 + 0.2
    # diferença absoluta menor que a tolerância
    assert abs(resultado - 0.3) < 1e-9
    # ou, com a função pronta do Python
    assert math.isclose(resultado, 0.3)
```

</td>
<td>

```python
import pytest

def test_com_approx():
    resultado = 0.1 + 0.2
    # o approx já traz uma tolerância padrão
    assert resultado == pytest.approx(0.3)
```

</td>
</tr>
</table>

Rodando os quatro testes de `test_approx.py`:

```python
import pytest

def test_sem_approx():
    assert 0.1 + 0.2 == 0.3                                     # [1] falha: 0.30000000000000004 != 0.3

def test_com_approx():
    assert 0.1 + 0.2 == pytest.approx(0.3)                      # [2] passa: dentro da margem padrão

def test_lista():
    assert [0.1 + 0.2, 0.2 + 0.4] == pytest.approx([0.3, 0.6])  # [3] compara item a item

def test_tolerancia_estourada():
    assert 9.79 == pytest.approx(9.81, abs=0.01)                # [4] margem ±0.01, mas a diferença é 0.02 → falha
```

```text
F..F                                                                     [100%]
_______________________________ test_sem_approx ________________________________
>       assert 0.1 + 0.2 == 0.3
E       assert (0.1 + 0.2) == 0.3
_________________________ test_tolerancia_estourada ___________________________
>       assert 9.79 == pytest.approx(9.81, abs=0.01)
E       assert 9.79 == 9.81 ± 1.0e-02
E         comparison failed
E         Obtained: 9.79
E         Expected: 9.81 ± 1.0e-02
2 failed, 2 passed in 0.02s
```

(encurtado)

📘 **A margem padrão:** sem argumentos, o `approx` aceita uma diferença **relativa** de um milionésimo (`rel=1e-6`) do valor esperado. O próprio objeto mostra a margem:

```python
>>> pytest.approx(0.3)
0.3 ± 3.0e-07
>>> pytest.approx(300)
300 ± 3.0e-04
```

Ou seja, a margem **cresce com o valor**. Para fixar uma margem absoluta, use `abs=` (ex.: `abs=0.01`).

| | `math.isclose` | `pytest.approx` |
|---|---|---|
| Margem padrão | relativa `1e-09` (mais rígida) | relativa `1e-06` |
| Listas e dicts | não | sim |
| Mensagem quando falha | `assert False`, com a chamada `isclose(9.79, 9.81, abs_tol=0.01)` | `Obtained: 9.79` / `Expected: 9.81 ± 1.0e-02`: o obtido, o esperado e a margem, separados |

💬 **Opinião técnica:** na prova, use `approx` sempre que comparar um `float` calculado, como porcentagem de cota (`260 / 300 = 0.8666…`) ou tamanho em MB. Para `int` e `str` não precisa.

---

## 5. Fixture: o que é e como é pedida

✏️ **Sua anotação:**
> Quando o pytest executa um teste, ele examina os parâmetros na assinatura da função de teste e procura por fixtures que tenham os mesmos nomes que esses parâmetros. Assim que o pytest encontra, ele executa essas fixtures, captura o que elas retornarem **(se retornarem algo)** e passa esses objetos para a função de teste como argumentos.

**Assinatura** é a linha do `def` com os parâmetros: em `def test_fruit_salad(fruit_bowl):`, o parâmetro `fruit_bowl` é um **pedido** (*request*). O pytest procura uma fixture chamada `fruit_bowl`.

### O padrão Arrange, Act, Assert

Os comentários do exemplo da documentação seguem um padrão de teste com três fases:

| Fase | Em português | Quem faz | No D1 |
|---|---|---|---|
| **Arrange** | Preparar | Normalmente as fixtures | "Step 1. Test Data Design" |
| **Act** | Agir: chamar o que está sendo testado | O teste | "Step 2. API Test / Unit Test" |
| **Assert** | Verificar | O teste | Os `assert` |

### Exemplo comentado

```python
import pytest


class Fruit:                                  # [1] classe da fruta (o "sistema" testado)
    def __init__(self, name):
        self.name = name
        self.cubed = False                    # [1] começa NÃO picada

    def cube(self):
        self.cubed = True                     # [1] picar = mudar o estado para True


class FruitSalad:                             # [2] a salada pica todas as frutas ao ser criada
    def __init__(self, *fruit_bowl):          # [2] *: recebe quantas frutas vierem, numa tupla
        self.fruit = fruit_bowl
        self._cube_fruit()                    # [2] o "_" indica método de uso interno

    def _cube_fruit(self):
        for fruit in self.fruit:
            fruit.cube()                      # [1] chama o método de cada fruta


# Arrange
@pytest.fixture                               # [3] decorador: transforma a função em fixture
def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]  # [3] o que o teste vai receber


def test_fruit_salad(fruit_bowl):             # [3] o PARÂMETRO pede a fixture pelo nome
    # Act
    fruit_salad = FruitSalad(*fruit_bowl)     # [2] *lista "abre" a lista: vira FruitSalad(maçã, banana)

    # Assert
    assert all(fruit.cubed for fruit in fruit_salad.fruit)   # [4] all = TODAS são True?
```

`all(...)` é o irmão do `any` que você estudou no Dia 01 (`Funcao any em Python.md`). O `any` pergunta se **pelo menos uma** é verdadeira; o `all` pergunta se **todas** são.

### Manual × automatizado

<table>
<tr>
<th>Manual (a "tradução" da documentação)</th>
<th>Automatizado (pytest)</th>
</tr>
<tr>
<td>

```python
def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]


def test_fruit_salad(fruit_bowl):
    fruit_salad = FruitSalad(*fruit_bowl)
    assert all(fruit.cubed for fruit in fruit_salad.fruit)


# Arrange: VOCÊ chama a fixture...
bowl = fruit_bowl()
# ...e VOCÊ passa o resultado para o teste
test_fruit_salad(fruit_bowl=bowl)
```

</td>
<td>

```python
@pytest.fixture
def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]


def test_fruit_salad(fruit_bowl):
    fruit_salad = FruitSalad(*fruit_bowl)
    assert all(fruit.cubed for fruit in fruit_salad.fruit)


# nada aqui embaixo: o pytest
# lê o parâmetro "fruit_bowl", acha a fixture,
# chama e passa o resultado
```

</td>
</tr>
</table>

### ERROR × FAILED: quem quebrou?

📘 **Fato:** quando a **fixture** lança uma exceção, o teste nem começa. O pytest marca **`E` (ERROR)**, não **`F` (FAILED)**:

```python
import pytest

@pytest.fixture
def pasta():
    raise ConnectionError("API fora do ar")   # [1] quebra no Arrange

def test_usa_pasta(pasta):                    # [1] nunca chega a rodar
    assert pasta == "docs"

def test_falha_no_assert():
    assert 1 == 2                             # [2] quebra no Assert
```

```text
EF                                                                       [100%]
==================================== ERRORS ====================================
_______________________ ERROR at setup of test_usa_pasta _______________________
    @pytest.fixture
    def pasta():
>       raise ConnectionError("API fora do ar")
E       ConnectionError: API fora do ar
=================================== FAILURES ===================================
_____________________________ test_falha_no_assert _____________________________
>       assert 1 == 2
E       assert 1 == 2
=========================== short test summary info ============================
FAILED test_error.py::test_falha_no_assert - assert 1 == 2
ERROR test_error.py::test_usa_pasta - ConnectionError: API fora do ar
1 failed, 1 error in 0.02s
```

(encurtado)

| Marca | Seção | Significa | O que investigar |
|---|---|---|---|
| `F` FAILED | `FAILURES` | O teste rodou e um `assert` deu falso | O **sistema** ou o **valor esperado** |
| `E` ERROR | `ERRORS`, com `ERROR at setup of…` | Algo quebrou **fora** do corpo do teste: na fixture (setup) ou na limpeza (teardown) | A **preparação**: servidor no ar? arquivo existe? |

💬 **Opinião técnica:** isso importa no relatório da prova. Um `ERROR` em massa no D1 quase sempre é o `api_server` ou o `db_engine` falhando, não um bug da API.

---

## 6. Fixture que pede outra fixture

✏️ **Sua anotação:**
> Isso é benéfico, pois permite dividir requisitos complexos em funções mais simples e organizadas. Os fixtures no pytest SOLICITAM fixtures da mesma forma que os testes. Todas as mesmas regras de requisição se aplicam aos fixtures que são solicitados para teste.

Comentado no seu padrão:

```python
# contents of test_append.py
import pytest


# Arrange
@pytest.fixture
def first_entry():                # [1] fixture "folha": não pede nenhuma outra
    return "a"                    # [1] entrega "a" para quem pedir first_entry


# Arrange
@pytest.fixture
def order(first_entry):           # [2] PEDE first_entry pelo nome do parâmetro, como um teste faria
    return [first_entry]          # [2] recebe "a" de [1] e devolve a lista ["a"]


def test_string(order):           # [3] o teste só pede order. Não sabe que order depende de first_entry
    # Act
    order.append("b")             # [3] a lista vira ["a", "b"]

    # Assert
    assert order == ["a", "b"]    # [3] passa
```

**A ordem que o pytest monta sozinho:** o teste pede `order` → `order` pede `first_entry` → roda `first_entry` [1] → roda `order` [2] → roda o teste [3]. Isso é um **grafo de dependências**: o pytest resolve de baixo para cima.

<table>
<tr>
<th>Manual</th>
<th>Automatizado (pytest)</th>
</tr>
<tr>
<td>

```python
def first_entry():
    return "a"


def order(first_entry):
    return [first_entry]


def test_string(order):
    order.append("b")
    assert order == ["a", "b"]


# você resolve a ordem na mão
entry = first_entry()
the_list = order(first_entry=entry)
test_string(order=the_list)
```

</td>
<td>

```python
@pytest.fixture
def first_entry():
    return "a"


@pytest.fixture
def order(first_entry):
    return [first_entry]


def test_string(order):
    order.append("b")
    assert order == ["a", "b"]


# o pytest descobre que precisa de
# first_entry antes de order
```

</td>
</tr>
</table>

No D1: `base_url(api_server)` e `db(db_engine)` são exatamente isso.

---

## 7. Fixtures são reutilizáveis

✏️ **Sua anotação:**
> Isso é extremamente útil para garantir que os testes não sejam afetados uns pelos outros. Podemos usar esse sistema para garantir que cada teste receba seu próprio lote de dados novo e comece de um estado limpo, para que possa fornecer resultados consistentes e repetíveis.
>
> Cada teste recebe sua própria cópia desse objeto list. Ou seja, a fixture `order` está executando duas vezes (o mesmo vale para `first_entry`).

📘 **Prova:** mesmo código da seção 6, com um `print` do `id` da lista:

```python
@pytest.fixture
def order(first_entry):
    lista = [first_entry]
    print(f"\n  order criada: id={id(lista)}")   # [1] id diferente = objeto diferente
    return lista

def test_string(order):
    order.append("b")             # [2] mexe só na lista DESTE teste
    assert order == ["a", "b"]

def test_int(order):
    order.append(2)               # [2] recebe uma lista nova: ["a"], sem o "b" do teste anterior
    assert order == ["a", 2]
```

```text
  order criada: id=140034553704000
.
  order criada: id=140034553707712
.
2 passed in 0.00s
```

Se as duas fixtures rodassem uma vez só, o `test_int` receberia `["a", "b"]` e falharia. Isso é o **escopo `function`**, o padrão ([seção 11](#11-escopos)).

<table>
<tr>
<th>Manual</th>
<th>Automatizado (pytest)</th>
</tr>
<tr>
<td>

```python
# teste 1: tudo criado do zero
entry = first_entry()
the_list = order(first_entry=entry)
test_string(order=the_list)

# teste 2: tudo criado DE NOVO
entry = first_entry()
the_list = order(first_entry=entry)
test_int(order=the_list)
```

</td>
<td>

```python
def test_string(order):
    order.append("b")
    assert order == ["a", "b"]


def test_int(order):
    order.append(2)
    assert order == ["a", 2]

# o pytest repete o "criar do zero"
# antes de cada teste
```

</td>
</tr>
</table>

---

## 8. Pedir várias fixtures de uma vez

✏️ **Sua anotação:**
> Os testes e as fixtures não se limitam a solicitar uma única fixture por vez. Eles podem solicitar quantas quiserem.

```python
import pytest


@pytest.fixture
def first_entry():
    return "a"                                   # [1]


@pytest.fixture
def second_entry():
    return 2                                     # [2]


@pytest.fixture
def order(first_entry, second_entry):            # [3] pede duas fixtures: [1] e [2]
    return [first_entry, second_entry]           # [3] ["a", 2]


@pytest.fixture
def expected_list():
    return ["a", 2, 3.0]                         # [4] o resultado esperado também pode ser fixture


def test_string(order, expected_list):           # [5] o teste pede duas fixtures: [3] e [4]
    order.append(3.0)
    assert order == expected_list                # [5] ["a", 2, 3.0] == ["a", 2, 3.0]
```

No D1: `def test_13_...(self, db, monkeypatch, base_url, row)` pede quatro de uma vez (`row` vem do `parametrize`).

---

## 9. Cache dentro do mesmo teste

✏️ **Sua anotação (reescrita, porque a tradução ficou confusa):**
> As fixtures também podem ser pedidas mais de uma vez **no mesmo teste**, e o pytest não as executa de novo **para esse teste**. Dá para pedir uma fixture em várias fixtures que dependem dela, e até no próprio teste, sem que ela rode mais de uma vez.

🔧 **Correção:** o seu texto dizia "o teste append_first e o teste test_string_only". `append_first` é uma **fixture**, não um teste. O "orderF" era digitação.

```python
import pytest


@pytest.fixture
def first_entry():
    return "a"


@pytest.fixture
def order():
    print("\n  order executou")               # [1] prova de quantas vezes roda
    return []


# Act
@pytest.fixture
def append_first(order, first_entry):         # [2] pede order
    return order.append(first_entry)          # [3] .append devolve None: a fixture serve só pelo EFEITO


def test_string_only(append_first, order, first_entry):   # [2] o teste TAMBÉM pede order
    assert order == [first_entry]             # [4] é a mesma lista que o append_first modificou
```

```text
  order executou
.
1 passed in 0.00s
```

📘 `order` foi pedida **duas vezes** (pelo `append_first` e pelo teste), mas rodou **uma**. Dentro de um teste, todo mundo que pede `order` recebe **o mesmo objeto**: a cache vale para aquele teste. Por isso, o teste vê o `"a"` que o `append_first` colocou.

⚠️ **[3]** `list.append()` modifica a lista e devolve `None`. Então `append_first` **vale `None`**, e tudo bem: ninguém usa o valor dela, só o efeito. É o mesmo `None` do `TypeError: 'NoneType' object is not iterable` do Dia 03.

| | Mesmo teste | Testes diferentes |
|---|---|---|
| A fixture roda | **1 vez**, e todos recebem o mesmo objeto | **1 vez por teste** (no escopo `function`) |
| Seção | Esta | [7](#7-fixtures-são-reutilizáveis) |

---

## 10. Autouse: fixture que ninguém precisa pedir

✏️ **Sua anotação:**
> Às vezes, você pode querer ter uma fixture (ou até mesmo várias) da qual todos os seus testes dependerão. As fixtures de "uso automático" são uma maneira conveniente de fazer com que todos os testes as solicitem automaticamente. Isso pode eliminar muitas solicitações redundantes.

```python
import pytest


@pytest.fixture
def first_entry():
    return "a"


@pytest.fixture
def order(first_entry):
    return []


@pytest.fixture(autouse=True)                 # [1] autouse: roda em TODO teste que ela alcança
def append_first(order, first_entry):
    return order.append(first_entry)


def test_string_only(order, first_entry):     # [1] não pediu append_first...
    assert order == [first_entry]             # [1] ...mas o "a" já está lá


def test_string_and_int(order, first_entry):
    order.append(2)
    assert order == [first_entry, 2]
```

`--setup-show` mostra o `append_first` rodando sem ter sido pedido:

```text
        SETUP    F first_entry
        SETUP    F order (fixtures used: first_entry)
        SETUP    F append_first (fixtures used: first_entry, order)
        test_autouse.py::test_string_only (fixtures used: append_first, first_entry, order).
        TEARDOWN F append_first
        TEARDOWN F order
        TEARDOWN F first_entry
        SETUP    F first_entry
        ...
2 passed in 0.00s
```

📘 **"Que ela alcança"** depende de onde a fixture está:

| Onde a `autouse` está | Roda para |
|---|---|
| Em um arquivo de teste | Todos os testes desse arquivo |
| Dentro de uma classe | Todos os testes dessa classe |
| Em um `conftest.py` | Todos os testes da pasta e das subpastas |

💡 **Recomendação:** use `autouse` para **limpar ou restaurar estado** que todo teste precisa encontrar limpo. O D1 pede algo assim no `test_16`: *"reset AuxiliaryUtils class attrs via monkeypatch for test isolation"*. ⚠️ Cuidado com `autouse` no `conftest.py` raiz: ela roda em **todos** os testes, até nos que não precisam, e esconde o que cada teste usa.

---

## 11. Escopos

✏️ **Sua anotação (com as correções 🔧 aplicadas):**
> As fixtures são criadas quando um teste as pede pela primeira vez e são destruídas de acordo com o seu `scope` (escopo).


| `scope` | A fixture é destruída… | Quantas vezes roda | No D1 |
|---|---|---|---|
| `"function"` (padrão) | no fim de **cada teste** | 1 por teste | `db`, `unique_name` |
| `"class"` | depois do **último teste da classe** | 1 por classe | não usa |
| `"module"` | depois do **último teste do arquivo** (`.py`) | 1 por arquivo | não usa |
| `"package"` | depois do último teste do **pacote**, uma pasta com `__init__.py`, incluindo as subpastas | 1 por pacote | não usa: a pasta `test/` do D1 não tem `__init__.py` |
| `"session"` | no **fim da execução** do pytest | 1 no total | `api_server`, `base_url`, `db_engine` |

**Escopo** é por quanto tempo a fixture vive e, portanto, **quantos testes compartilham o mesmo objeto**.

### Visual: function × class (e os outros)

![Escopo function × class × module × session](imagens/01_escopo_function_x_class.png)

Saída real que gerou a imagem (`python -m pytest -q --setup-show test_escopos.py`). A coluna da letra diz o escopo, e o recuo mostra quem está "dentro" de quem:

```text
      SETUP    C f_class                       ← class: criada antes do 1º teste da TestA
        SETUP    F f_function                  ← function: criada para o test_1
        test_escopos.py::TestA::test_1 (fixtures used: f_class, f_function).
        TEARDOWN F f_function                  ← function: destruída logo depois do test_1
        SETUP    F f_function                  ← nova, para o test_2
        test_escopos.py::TestA::test_2 (fixtures used: f_class, f_function).
        TEARDOWN F f_function
        SETUP    F f_function
        test_escopos.py::TestA::test_3 (fixtures used: f_class, f_function).
        TEARDOWN F f_function
      TEARDOWN C f_class                       ← class: só depois do ÚLTIMO teste da TestA
      SETUP    C f_class                       ← outra instância para a TestB
        ...
7 passed in 0.01s
```

E `module` com `session`, em dois arquivos (`test_mod_a.py` com 2 testes e `test_mod_b.py` com 1):

```text
SETUP    S f_session                           ← session: uma vez para a execução inteira
    SETUP    M f_module
        test_mod_a.py::test_a1 (fixtures used: f_module, f_session).
        test_mod_a.py::test_a2 (fixtures used: f_module, f_session).
    TEARDOWN M f_module                        ← module: morre no fim do arquivo A
        test_mod_b.py::test_b1 (fixtures used: f_session).
TEARDOWN S f_session                           ← session: morre no fim de tudo
3 passed in 0.01s
```

📘 **Fato medido:** dentro de um teste, a fixture de escopo **maior** é montada primeiro (o `SETUP C` vem antes do `SETUP F`).

### A regra de ouro: maior não pede menor

📘 Uma fixture pode pedir outra de escopo **igual ou maior**, mas **nunca menor**. `db` (function) pede `db_engine` (session): pode. O contrário dá erro:

```python
@pytest.fixture                         # function
def nome_unico():
    return "pasta_1"

@pytest.fixture(scope="session")
def pasta_global(nome_unico):           # session pedindo function → ERRO
    return nome_unico
```

```text
E                                                                        [100%]
___________________________ ERROR at setup of test_x ___________________________
ScopeMismatch: You tried to access the function scoped fixture nome_unico with a session scoped request object, involved factories:
test_mismatch.py:7:  def pasta_global(nome_unico)
test_mismatch.py:3:  def nome_unico()
1 error in 0.01s
```

**Por quê:** `pasta_global` vive a sessão inteira, mas `nome_unico` morre no fim do primeiro teste. A fixture longa ficaria segurando algo já destruído.

### Dynamic scope

✏️ **Sua pergunta:** *"(Será necessário essa parte?)"*

**Para a prova, não.** 💬 O D1 já define os escopos fixos no `conftest.py`, e você não precisa trocá-los pela linha de comando. A explicação e um exemplo que roda estão no `Fora da prova - fixtures.md`.

---

## 12. scope module e a conexão SMTP

✏️ **Sua anotação:**
> Eu não sei isso sobre conexão com servidor SMTP, mas com `scope="module"` no `@pytest.fixture` podemos criar essa conexão, fazendo outras funções de teste receberem essa conexão. Para que isso serviria e mais? Se encaixaria na competição? Traga código e sua avaliação no pytest de exemplo.

### O que é SMTP, em duas linhas

**SMTP** (*Simple Mail Transfer Protocol*) é o protocolo que os programas usam para **enviar** e-mail. Um **servidor SMTP**, como o `smtp.gmail.com`, é a "agência dos correios" que recebe a mensagem e a encaminha. No Python, quem fala SMTP é o módulo `smtplib`.

### Para que serve o `scope="module"` aqui

Abrir a conexão com um servidor é **caro**: a rede vai e volta, e há uma negociação de segurança. Com `function`, cada teste abriria e fecharia uma conexão. Com `module`, o **arquivo inteiro** usa uma só:

| | `scope="function"` | `scope="module"` |
|---|---|---|
| Conexões abertas em um arquivo com 10 testes | 10 | 1 |
| Os testes compartilham o objeto? | Não, cada um tem o seu | **Sim** |
| Risco | Mais lento | Um teste pode deixar "sujeira" para o próximo |

### Se encaixa na competição?

- **O conceito, sim.** É a mesma ideia do `api_server` e do `db_engine` do D1: subir o servidor e recriar o banco é caro, então acontece uma vez (`session`).
- **O SMTP, não.** 📘 A Lista de Infraestrutura não tem servidor de e-mail, e o `smtp.gmail.com` exige internet. O exemplo da documentação nem roda na prova. A versão SMTP comentada, com o `request.module`, está no `Fora da prova - fixtures.md`.

### Código que roda: a mesma ideia com SQLite

O banco do D1 é SQLite, e o módulo `sqlite3` já vem com o Python. Abrir uma conexão é o "caro" do exemplo:

```python
import sqlite3

import pytest


@pytest.fixture(scope="module")                # [1] UMA conexão para o arquivo inteiro
def conexao():
    con = sqlite3.connect(":memory:")          # [2] ":memory:" = banco que existe só na memória
    con.execute("CREATE TABLE pasta (nome TEXT)")
    print(f"\n  >>> conexão aberta: {con}")
    yield con                                  # [3] entrega a MESMA conexão para todos os testes
    con.close()                                # [3] teardown: fecha depois do último teste do arquivo
    print(f"\n  <<< conexão fechada: {con}")


def test_insere(conexao):
    conexao.execute("INSERT INTO pasta VALUES ('docs')")       # [4] este teste MUDA o banco
    total = conexao.execute("SELECT COUNT(*) FROM pasta").fetchone()[0]
    assert total == 1


def test_conta(conexao):
    total = conexao.execute("SELECT COUNT(*) FROM pasta").fetchone()[0]
    assert total == 1                          # [4] ⚠️ só passa porque o test_insere rodou antes
```

Avaliação no pytest (`python -m pytest -q -s --setup-show test_conexao_modulo.py`):

```text
  >>> conexão aberta: <sqlite3.Connection object at 0x7f6925e1c540>

    SETUP    M conexao                                    ← M: module, montada UMA vez
        test_conexao_modulo.py::test_insere (fixtures used: conexao).
        test_conexao_modulo.py::test_conta (fixtures used: conexao).
  <<< conexão fechada: <sqlite3.Connection object at 0x7f6925e1c540>

    TEARDOWN M conexao                                    ← fechada depois do último teste do arquivo
2 passed in 0.06s
```

O mesmo endereço (`0x7f6925e1c540`) na abertura e no fechamento prova que foi **um só** objeto.

⚠️ **O preço do compartilhamento:** rodando só o segundo teste (`-k test_conta`):

```text
test_conexao_modulo.py:24: assert 0 == 1
FAILED test_conexao_modulo.py::test_conta - assert 0 == 1
1 failed, 1 deselected in 0.01s
```

O `test_conta` **depende** do `test_insere`. Isso é um teste mal desenhado: ele passa ou falha conforme a ordem. 💡 **Recomendação:** com `module` ou `session`, compartilhe o que é **caro e não muda** (a conexão, o servidor, a URL). Os dados que cada teste cria devem ser **únicos** (`unique_name`) ou limpos no teardown. É por isso que o D1 tem `db_engine` em `session`, mas `db` em `function`.

---

## 13. Teardown com yield

✏️ **Sua anotação (com as correções 🔧 aplicadas):**
> Para evitar que um teste interfira em outro (e para não sobrecarregar o sistema com montanhas de dados), existem duas formas de fazer a limpeza. A primeira são as **yield fixtures**: o `yield` entra no lugar do `return`.
>
> Assim que o pytest determina uma ordem linear para as fixtures, ele executa cada uma até que ela **retorne ou faça `yield`**, e passa para a próxima da lista. Quando o teste termina, o pytest percorre a lista de novo, mas **na ordem inversa**, pegando cada fixture que **fez `yield`** e executando o código que vem **depois** do `yield`.



🔧 **Precisão:** "o `yield` substitui o `return`" está quase certo. Ele faz duas coisas: **entrega o valor** (como o `return`) e **marca onde o teardown começa** (o `return` não faz isso). A outra forma de limpeza, o `addfinalizer`, está no `Fora da prova - fixtures.md`.

### O exemplo do e-mail

✏️ **Sua anotação:**
> Digamos que queremos testar o envio de e-mail de um usuário para outro. Primeiro, precisamos criar cada usuário, depois enviar o e-mail de um usuário para o outro e, por fim, verificar se o outro usuário recebeu a mensagem em sua caixa de entrada. Se quisermos limpar os dados após a execução do teste, provavelmente precisaremos garantir que a caixa de entrada do outro usuário esteja vazia antes de excluí-lo; caso contrário, o sistema poderá apresentar erros.

As suas imagens desse trecho:

![A jornada do teste: do envio à limpeza](imagens/02_jornada_do_teste_de_email.jpg)

![Fluxograma do teste de envio de e-mail](imagens/03_fluxograma_do_teste_de_email.jpg)

💬 **Duas observações sobre as imagens:** o fluxo está certo, mas no código (1) o `assert` só confere se o e-mail **chegou**, sem conferir remetente nem conteúdo, e (2) os usuários **não** são apagados juntos: o B é apagado primeiro e o A por último. A ordem exata é a do diagrama abaixo, feito a partir da execução real:

![Ordem real do setup e do teardown no teste de e-mail](imagens/04_ordem_setup_teardown_email.png)

O sistema testado (`emaillib.py`):

```python
# content of emaillib.py
class MailAdminClient:                       # [1] o administrador: cria e apaga usuários
    def create_user(self):
        return MailUser()

    def delete_user(self, user):
        # do some cleanup
        pass                                 # [1] pass = "não faz nada" (aqui é só ilustração)


class MailUser:                              # [2] um usuário com caixa de entrada
    def __init__(self):
        self.inbox = []                      # [2] a caixa começa vazia

    def send_email(self, email, other):
        other.inbox.append(email)            # [2] enviar = colocar na caixa do OUTRO

    def clear_mailbox(self):
        self.inbox.clear()                   # [2] esvazia a caixa


class Email:                                 # [3] só guarda assunto e corpo
    def __init__(self, subject, body):
        self.subject = subject
        self.body = body
```

O teste:

```python
# content of test_emaillib.py
from emaillib import Email, MailAdminClient

import pytest


@pytest.fixture
def mail_admin():
    return MailAdminClient()                 # [1] return: não tem nada para desfazer


@pytest.fixture
def sending_user(mail_admin):
    user = mail_admin.create_user()          # [2] SETUP: cria o usuário A
    yield user                               # [2] entrega A e PAUSA aqui até o teste acabar
    mail_admin.delete_user(user)             # [2] TEARDOWN: apaga A


@pytest.fixture
def receiving_user(mail_admin):
    user = mail_admin.create_user()          # [3] SETUP: cria o usuário B
    yield user                               # [3] entrega B e pausa
    user.clear_mailbox()                     # [3] TEARDOWN 1º: esvazia a caixa de B...
    mail_admin.delete_user(user)             # [3] ...e só depois apaga B


def test_email_received(sending_user, receiving_user):
    email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(email, receiving_user)   # [4] Act: A envia para B
    assert email in receiving_user.inbox             # [4] Assert: chegou na caixa de B?
```

✏️ **Sua anotação:**
> Como `receiving_user` foi a última fixture a ser executada durante a montagem, ela é a primeira a ser executada durante a desmontagem.

```text
$ python -m pytest -q --setup-show test_emaillib.py
        SETUP    F mail_admin
        SETUP    F sending_user (fixtures used: mail_admin)
        SETUP    F receiving_user (fixtures used: mail_admin)
        test_emaillib.py::test_email_received (fixtures used: mail_admin, receiving_user, sending_user).
        TEARDOWN F receiving_user
        TEARDOWN F sending_user
        TEARDOWN F mail_admin
1 passed in 0.00s
```

**Por que esvaziar a caixa antes de apagar?** 💬 Em muitos sistemas com banco de dados, a mensagem "aponta" para o usuário (é a *chave estrangeira*). Apagar o usuário com mensagens ainda apontando para ele dá erro de integridade. Por isso, primeiro saem as mensagens, depois o usuário.

### O teardown roda mesmo quando o teste falha

📘 **Fato medido:** se o `assert` falha, o código depois do `yield` **roda do mesmo jeito**. Na simulação da [seção 15](#15-estrutura-segura-em-5-passos-com-selenium), com o `assert` falhando, o usuário foi apagado e o navegador foi fechado.

💬 Então por que o `db` do D1 usa `try`/`finally` em volta do `yield`? É um **cinto de segurança a mais**: o `finally` também cobre casos raros, como a execução interrompida no meio. Não atrapalha, e é um bom hábito em fixtures que abrem recursos.

### Quando o teardown NÃO roda

📘 **Fato:** se a fixture quebra **antes** do `yield`, o teardown **dela** não roda, porque ela nunca chegou ao ponto de pausa:

```python
@pytest.fixture
def yield_quebrado():
    raise RuntimeError("setup quebrou antes do yield")   # [1] quebra aqui...
    yield
    print("nunca roda")                                  # [1] ...então esta linha nunca acontece
```

```text
ERROR test_finalizer_antes.py::test_b - RuntimeError: setup quebrou antes do yield
```

E `nunca roda` não aparece na saída. As **outras** fixtures, que já tinham chegado ao `yield`, são desmontadas normalmente. É isso que torna a próxima seção importante.

### "Já sabendo yield, preciso aprender `addfinalizer`?"

✏️ **Sua pergunta:** *"Já sabendo yield, seria necessário aprender isso? Adicionando finalizadores diretamente."*

**Para escrever código na prova, não.** 💬 O `yield` faz tudo o que você precisa, e o D1 usa só `yield`. A documentação considera o `yield` a opção mais limpa e direta, e o Ruff, o *linter* que você instalou no curso do dunossauro, tem até uma regra que avisa quando um `addfinalizer` é desnecessário (PT021). Vale **reconhecer** o `addfinalizer` se ele aparecer em código antigo. A explicação completa, com código e saídas, está no `Fora da prova - fixtures.md`.

---

## 14. Teardown seguro

✏️ **Sua anotação:**
> Um erro pode deixar vestígios dos nossos testes, o que pode causar problemas adicionais rapidamente.
>
> Esta versão é muito mais compacta, mas também é mais difícil de ler, não tem nomes descritivos para as fixtures e nenhuma delas pode ser reutilizada facilmente. Existe também um problema mais sério: se alguma dessas etapas de configuração gerar uma exceção, nenhum código de desmontagem será executado.

Para **provar** o "problema mais sério", fiz o `send_email` quebrar de propósito e guardei numa lista quem ainda existe no sistema. Os dois arquivos usam o mesmo sistema quebrado:

<table>
<tr>
<th>Compacta: tudo numa fixture só</th>
<th>Segura: uma fixture por ação</th>
</tr>
<tr>
<td>

```python
@pytest.fixture
def setup():
    mail_admin = MailAdminClient()
    sending_user = mail_admin.create_user("A")
    receiving_user = mail_admin.create_user("B")
    # explode aqui ↓
    sending_user.send_email("Hey!", receiving_user)
    yield receiving_user
    # nada daqui para baixo roda:
    receiving_user.clear_mailbox()
    mail_admin.delete_user(sending_user)
    mail_admin.delete_user(receiving_user)
```

</td>
<td>

```python
@pytest.fixture
def sending_user(mail_admin):
    user = mail_admin.create_user("A")
    yield user
    mail_admin.delete_user(user)


@pytest.fixture
def receiving_user(mail_admin):
    user = mail_admin.create_user("B")
    yield user
    user.clear_mailbox()
    mail_admin.delete_user(user)


@pytest.fixture
def email(sending_user, receiving_user):
    # explode aqui ↓
    sending_user.send_email("Hey!", receiving_user)
    return "Hey!"
```

</td>
</tr>
<tr>
<td>

```text
E
  usuários que sobraram: ['A', 'B']
ERROR ... ConnectionError: servidor de e-mail caiu
```

</td>
<td>

```text
SETUP    F receiving_user
SETUP    F sending_user
SETUP    F email  E
TEARDOWN F email
TEARDOWN F sending_user
TEARDOWN F receiving_user
  usuários que sobraram: []
ERROR ... ConnectionError: servidor de e-mail caiu
```

</td>
</tr>
</table>

(saídas encurtadas)

**O que aconteceu:**

- **Compacta:** A e B foram criados, o envio quebrou **antes do `yield`**, e o teardown inteiro foi perdido. A e B **ficaram no sistema**. No próximo teste com os mesmos nomes, viria um erro de "usuário já existe", que não tem nada a ver com o que está sendo testado.
- **Segura:** `sending_user` e `receiving_user` chegaram ao `yield`, então o pytest os desmontou, mesmo com o `email` quebrando. Só ficou sem limpeza quem **não chegou** a criar nada.

✏️ **Sua anotação:**
> Uma opção seria usar o método `addfinalizer` em vez de fixtures com `yield`, mas isso poderia se tornar bastante complexo e difícil de manter (e não seria mais compacto).

---

## 15. Estrutura segura em 5 passos com Selenium

📘 **Por que isto é da prova:** a Lista de Infraestrutura tem **Selenium (Python) 4.19.0** e **Chrome Driver**. O mesmo padrão de `driver` com `yield` vale para o **Appium**, que também está na lista.

✏️ **Sua anotação:**
> Para montar uma estrutura segura, cada fixture deve ficar limitada a **uma única ação que muda o estado**, junto com o código que a desfaz. A probabilidade de uma operação de alteração de estado falhar, mas ainda assim modificar o estado, é insignificante, já que a maioria dessas operações é baseada em transações. Portanto, se garantirmos que toda ação bem-sucedida de alteração de estado seja desfeita, colocando-a em uma fixture separada e isolando-a das outras ações que possam falhar, nossos testes terão a melhor chance de deixar o ambiente de teste do jeito que o encontraram.

🔧 **Correção:** o seu texto dizia "movendo-a para uma **função de teste** separada". O certo é "para uma **fixture** separada". A ação fica isolada em outra fixture, não em outro teste.

Dois termos novos:

- **Ação que muda o estado:** qualquer coisa que **deixa marca** no sistema: criar usuário, abrir navegador, subir arquivo, fazer login. Ler e conferir **não** mudam o estado.
- **Transação:** uma operação "tudo ou nada". Se a criação do usuário falha no meio, o banco desfaz o pedaço feito, e é como se nada tivesse acontecido. Por isso, uma fixture com **uma** ação só tem dois finais possíveis: fez tudo (e o teardown desfaz) ou não fez nada (e não há o que desfazer).

✏️ **Sua pergunta:** *"Consegue deixar esse passo a passo mais visual?"*

![Estrutura segura: os 5 passos e o que acontece em cada falha](imagens/05_estrutura_segura_5_passos.png)

### O código da documentação, comentado

✏️ **Sua anotação:**
> Neste exemplo, presume-se que certas fixtures (ou seja, `base_url` e `admin_credentials`) existam em outro lugar. Portanto, por enquanto, vamos assumir que elas existem e simplesmente não as estamos analisando.

Esse "outro lugar" seria o `conftest.py` (seção 2.8). Também são **inventados pela documentação** o `LoginPage` e o `LandingPage` (classes que representam uma página, o padrão *Page Object*), o `AdminApiClient` e o `User`. Eles não vêm do Selenium.

```python
from uuid import uuid4                          # [1] gera identificadores únicos
from urllib.parse import urljoin                # [2] junta URL base + caminho

from selenium.webdriver import Chrome           # [3] o navegador controlado pelo Selenium
import pytest

from src.utils.pages import LoginPage, LandingPage   # inventados pela documentação
from src.utils import AdminApiClient
from src.utils.data_types import User


@pytest.fixture
def admin_client(base_url, admin_credentials):
    return AdminApiClient(base_url, **admin_credentials)   # [4] ** abre o dict em argumentos nomeados
                                                           # [4] ex.: AdminApiClient(url, username=..., password=...)


@pytest.fixture
def user(admin_client):                         # PASSO 1: criar o usuário
    _user = User(name="Susan", username=f"testuser-{uuid4()}", password="P4$$word")  # [1] nome único
    admin_client.create_user(_user)             # [5] ação que muda o estado: cria no sistema
    yield _user
    admin_client.delete_user(_user)             # [5] desfaz exatamente essa ação


@pytest.fixture
def driver():                                   # PASSO 2: abrir o navegador
    _driver = Chrome()                          # [6] ação que muda o estado: abre o Chrome
    yield _driver
    _driver.quit()                              # [6] desfaz: fecha o navegador


@pytest.fixture
def login(driver, base_url, user):              # PASSOS 3 e 4: acessar /login e entrar
    driver.get(urljoin(base_url, "/login"))     # [2] abre http://.../login
    page = LoginPage(driver)
    page.login(user)                            # [7] sem yield: fechar o navegador [6] já encerra a sessão


@pytest.fixture
def landing_page(driver, login):                # pede login só para garantir que ele rodou antes
    return LandingPage(driver)


def test_name_on_landing_page_after_login(landing_page, user):   # PASSO 5: conferir
    assert landing_page.header == f"Welcome, {user.name}!"       # só lê: não muda o estado
```

`f"testuser-{uuid4()}"` [1] é a mesma ideia do `unique_name` do D1: um nome que não se repete entre execuções.

✏️ **Sua anotação:**
> A forma como as dependências estão dispostas torna incerto se `user` será executado antes de `driver`. Mas isso não é um problema, pois são operações atômicas e, portanto, não importa qual seja executada primeiro. O que importa é que, independentemente de qual seja executada primeiro, se uma delas gerar uma exceção enquanto a outra não geraria, nenhuma deixará rastros. Se `driver` for executado antes de `user` e `user` gerar uma exceção, o driver ainda será encerrado e o usuário nunca terá sido criado. E se `driver` fosse o que gerasse a exceção, o driver nunca teria sido iniciado e o usuário nunca teria sido criado.

**Atômica** = indivisível: ou acontece inteira, ou não acontece.

### A prova, rodando

Rodei uma **simulação** (o Selenium e a API de admin imitados com `print`; mock liberado no treino), forçando uma falha em cada passo. Saídas reais, encurtadas:

<table>
<tr>
<th>Sem falha</th>
<th>Falha ao criar o usuário (passo 1)</th>
</tr>
<tr>
<td>

```text
[2] navegador aberto
[1] API: usuário Susan criado
[3] navegador abriu /login
[4] login feito como Susan
[5] assert no cabeçalho: 'Welcome, Susan!'
.[1] API: usuário Susan apagado
[2] navegador fechado
RASTRO NO FIM: usuários=[] navegadores abertos=0
1 passed
```

</td>
<td>

```text
[2] navegador aberto
E [2] navegador fechado
RASTRO NO FIM: usuários=[] navegadores abertos=0
RuntimeError: API de admin recusou criar o usuário
1 error
```

</td>
</tr>
<tr>
<th>Falha no login (passos 3 e 4)</th>
<th>Falha no assert (passo 5)</th>
</tr>
<tr>
<td>

```text
[2] navegador aberto
[1] API: usuário Susan criado
[3] navegador abriu /login
E [1] API: usuário Susan apagado
[2] navegador fechado
RASTRO NO FIM: usuários=[] navegadores abertos=0
RuntimeError: botão de login não encontrado
1 error
```

</td>
<td>

```text
[2] navegador aberto
[1] API: usuário Susan criado
[3] navegador abriu /login
[4] login feito como Susan
[5] assert no cabeçalho: 'Welcome, Susan!'
F [1] API: usuário Susan apagado
[2] navegador fechado
RASTRO NO FIM: usuários=[] navegadores abertos=0
1 failed
```

</td>
</tr>
</table>

**Leitura:**

- Nesta execução, o pytest montou o **`driver` antes do `user`**, exatamente o caso que a sua anotação descreve. Na falha do passo 1, o navegador foi fechado e o usuário nunca existiu.
- Em **todos** os cenários: `usuários=[]` e `navegadores abertos=0`. **Zero rastro.**
- Repare no `E` (erro na preparação) e no `F` (falha no `assert`) da seção 5.

---

## 16. Várias verificações com segurança

✏️ **Sua anotação (com as correções 🔧 aplicadas):**
> Quando você quiser fazer várias verificações (`assert`) depois de toda essa preparação, o pytest oferece um caminho: amplie o escopo → transforme a etapa da ação (Act) em uma fixture `autouse` → garanta que todas as fixtures usadas sejam desse escopo maior.

🔧 **Correção:** "recurso de uso automático" e "todos os recursos" são traduções de *fixture*. Leia "fixture `autouse`" e "todas as fixtures".

### O problema

Com vários `assert` em **um** teste, o primeiro que falha **para** o teste, e os outros nunca são conferidos:

```python
def test_upload_tudo_junto():
    resposta = {"status": 201, "nome": "relatorio.txt", "tamanho": 16}
    assert resposta["status"] == 201
    assert resposta["nome"] == "relatório.txt"   # erro de propósito: para AQUI
    assert resposta["tamanho"] == 99             # também errado, mas nunca é conferido
```

```text
>       assert resposta["nome"] == "relatório.txt"   # erro de propósito
E       AssertionError: assert 'relatorio.txt' == 'relatório.txt'
E         - relatório.txt
E         ?      ^
E         + relatorio.txt
E         ?      ^
1 failed in 0.02s
```

O relatório mostra **1** problema, mas havia **2**. As linhas `-`, `+` e `?` são o *diff* do pytest: `-` é o lado **direito** do `==` (o esperado), `+` é o lado **esquerdo** (o obtido), e o `^` aponta o caractere diferente (o `ó`).

Separar em 3 testes resolve o relatório, mas com `scope="function"` o upload (o Act) rodaria **3 vezes**. Com Selenium, seriam 3 logins.

### A solução: `class` + `autouse` para o Act

```python
import pytest

ARMAZENAMENTO = {}                              # imitação do servidor (mock liberado no treino)


@pytest.fixture(scope="class")                  # [1] Arrange com escopo de classe
def pasta():
    ARMAZENAMENTO["docs"] = []
    yield "docs"
    del ARMAZENAMENTO["docs"]                   # [1] teardown depois do ÚLTIMO teste da classe


class TestUploadComSucesso:
    @pytest.fixture(scope="class", autouse=True)    # [2] o Act vira fixture: class + autouse
    def resposta(self, pasta):                      # [2] fixture dentro da classe recebe self
        print("\n  ACT: upload de relatorio.txt (roda 1 vez só)")
        ARMAZENAMENTO[pasta].append("relatorio.txt")
        return {"status": 201, "nome": "relatorio.txt", "tamanho": 16}

    def test_status(self, resposta):                # [3] cada teste: UM assert, só leitura
        assert resposta["status"] == 201

    def test_nome(self, resposta):                  # [3]
        assert resposta["nome"] == "relatório.txt"  # erro de propósito

    def test_aparece_na_listagem(self, pasta):      # [3]
        assert "relatorio.txt" in ARMAZENAMENTO[pasta]
```

```text
test_upload_varios_asserts.py::TestUploadComSucesso::test_status
  ACT: upload de relatorio.txt (roda 1 vez só)
PASSED
test_upload_varios_asserts.py::TestUploadComSucesso::test_nome FAILED
test_upload_varios_asserts.py::TestUploadComSucesso::test_aparece_na_listagem PASSED
========================= 1 failed, 2 passed in 0.01s ==========================
```

E o `--setup-show` confirma que o Act rodou **uma vez** (letra `C`):

```text
      SETUP    C pasta
      SETUP    C resposta (fixtures used: pasta)
        ...::test_status (fixtures used: pasta, resposta).
        ...::test_nome (fixtures used: pasta, resposta)F
        ...::test_aparece_na_listagem (fixtures used: pasta, resposta).
      TEARDOWN C resposta
      TEARDOWN C pasta
```

**Os três passos da sua anotação, no código:**

1. **Amplie o escopo:** `scope="class"` em [1] e [2].
2. **A ação vira `autouse`:** [2] roda antes do primeiro teste, sem ninguém pedir.
3. **Tudo no escopo maior:** se `pasta` fosse `function`, a `resposta` (class) não poderia pedi-la (seção 11, `ScopeMismatch`).

⚠️ Como os testes **compartilham** a mesma `resposta`, eles devem **só ler** ([3]). Se um teste mudar o objeto, o próximo vê a mudança (seção 12).

📘 A documentação faz o mesmo com o Selenium: o login vira uma fixture `class` + `autouse` dentro da classe, e cada teste confere uma coisa da página.

---

## 17. O objeto request

✏️ **Sua anotação:**
> Fixtures podem receber o objeto `request` para introspectar o contexto da função, da classe ou do módulo de teste "requisitante".

**Introspectar** é "olhar para dentro": a fixture descobre **quem a pediu**. 📘 O `request` é uma **fixture pronta** do pytest. Basta colocá-lo como parâmetro de uma fixture:

```python
import pytest


@pytest.fixture
def quem_pediu(request):                                     # [1] request é pedido como qualquer fixture
    print(f"\n  request.node.name     = {request.node.name}")         # [2] nome do teste (com o id do parametrize)
    print(f"  request.function      = {request.function.__name__}")   # [2] a função de teste
    print(f"  request.cls           = {request.cls}")                 # [3] a classe, ou None se não houver
    print(f"  request.module        = {request.module.__name__}")     # [3] o arquivo (módulo)
    print(f"  request.fixturename   = {request.fixturename}")         # [4] o nome desta fixture
    return request.node.name


class TestPasta:
    def test_criar(self, quem_pediu):
        assert quem_pediu == "test_criar"


@pytest.mark.parametrize("nome", ["docs"])
def test_solto(quem_pediu, nome):
    assert quem_pediu == "test_solto[docs]"
```

```text
  request.node.name     = test_criar
  request.function      = test_criar
  request.cls           = <class 'test_request.TestPasta'>
  request.module        = test_request
  request.fixturename   = quem_pediu
.
  request.node.name     = test_solto[docs]
  request.function      = test_solto
  request.cls           = None
  request.module        = test_request
  request.fixturename   = quem_pediu
.
2 passed in 0.01s
```

| Atributo | Para que serve | Prova? |
|---|---|---|
| `request.param` | O valor da vez numa **fixture parametrizada** | **Sim**: [seção 19](#19-fixtures-parametrizadas) |
| `request.node.name` | Nome do teste: útil para log ou para gerar nomes únicos | Útil |
| `request.module` / `request.cls` | Ler uma variável do arquivo ou da classe que pediu | Fora da prova |
| `request.node.get_closest_marker(...)` | Ler dados de um marcador `@pytest.mark...` | Fora da prova |
| `request.addfinalizer(...)` | Registrar uma limpeza | Fora da prova (o `yield` cobre) |

O exemplo do `smtpserver` lido com `request.module` e o de dados passados por marcador estão no `Fora da prova - fixtures.md`.

---

## 18. Fábrica como fixture

✏️ **Sua anotação:**
> O padrão "fábrica como fixture" pode ser útil quando o resultado de uma fixture é necessário várias vezes em um único teste. Em vez de retornar os dados diretamente, a fixture retorna uma função que gera os dados. Essa função pode então ser chamada várias vezes no teste. As fábricas podem ter parâmetros conforme necessário.

<table>
<tr>
<th>Fixture comum: 1 valor por teste</th>
<th>Fábrica: quantos valores o teste quiser</th>
</tr>
<tr>
<td>

```python
@pytest.fixture
def customer():
    return {"name": "Lisa", "orders": []}


def test_um_cliente(customer):
    # só existe a Lisa
    assert customer["name"] == "Lisa"
```

</td>
<td>

```python
@pytest.fixture
def make_customer_record():
    def _make_customer_record(name):
        return {"name": name, "orders": []}
    return _make_customer_record   # SEM ()


def test_customer_records(make_customer_record):
    customer_1 = make_customer_record("Lisa")
    customer_2 = make_customer_record("Mike")
    customer_3 = make_customer_record("Meredith")
```

</td>
</tr>
</table>

⚠️ O detalhe que faz funcionar: `return _make_customer_record` **sem parênteses** devolve **a função**. Com parênteses, devolveria o resultado de **uma** chamada.

### A fábrica do D1: `unique_name`

```python
@pytest.fixture(scope="function")
def unique_name():
    """Unique resource names for test data isolation."""
    def _make(prefix: str = "res", suffix: str = "") -> str:   # [1] função DENTRO da fixture
        return f"{prefix}_{uuid.uuid4().hex[:8]}{suffix}"      # [2] 8 caracteres aleatórios
    return _make                                               # [1] entrega a função


def test_nomes(unique_name):
    pasta = unique_name("folder")          # [3] prefixo "folder"
    arquivo = unique_name("file", ".txt")  # [3] prefixo e sufixo (extensão)
    padrao = unique_name()                 # [3] valores padrão: prefix="res", suffix=""
    print(f"\n  {pasta} | {arquivo} | {padrao}")
    assert pasta != unique_name("folder")  # [2] cada chamada gera um nome NOVO
```

```text
  folder_96ea7dcd | file_99277648.txt | res_783a5298
.
```

- **[2]** `uuid.uuid4()` gera um identificador aleatório (um UUID versão 4). `.hex` o transforma em 32 caracteres hexadecimais (0-9 e a-f), e `[:8]` pega os 8 primeiros.
- `prefix: str = "res"` é uma **anotação de tipo** (`: str`, só informativa) com **valor padrão** (`= "res"`). `-> str` informa o tipo do retorno.
- **Por que o D1 precisa disso:** o banco de teste é **compartilhado** entre execuções. Criar `"docs"` duas vezes daria "nome duplicado". Com `folder_96ea7dcd`, cada execução usa nomes que nunca existiram.

### Fábrica com limpeza

✏️ **Sua anotação:**
> Se os dados criados pela fábrica precisarem ser gerenciados, a fixture pode cuidar disso.

O exemplo da documentação usa `models.Customer` e `record.destroy()`, que são de um sistema inventado. Esta versão roda:

```python
import pytest

SISTEMA = []                          # imitação do banco


@pytest.fixture
def make_pasta():
    criadas = []                      # [1] a fixture anota TUDO o que a fábrica criou

    def _make_pasta(nome):
        SISTEMA.append(nome)          # [2] ação que muda o estado
        criadas.append(nome)          # [1] anota para limpar depois
        return nome

    yield _make_pasta                 # [3] yield em vez de return: agora existe teardown

    for nome in criadas:              # [4] teardown: desfaz cada criação anotada em [1]
        SISTEMA.remove(nome)
    print(f"\n  teardown apagou {criadas}; sobrou no sistema: {SISTEMA}")


def test_tres_pastas(make_pasta):
    make_pasta("docs")
    make_pasta("fotos")
    make_pasta("videos")
    assert len(SISTEMA) == 3
```

```text
.
  teardown apagou ['docs', 'fotos', 'videos']; sobrou no sistema: []
```

💬 **Opinião técnica:** este é o padrão mais útil do dia para a prova. Uma fábrica que **cria pela API** e **apaga no teardown** deixa o ambiente limpo, por mais pastas que o teste crie.

---

## 19. Fixtures parametrizadas

✏️ **Sua anotação:**
> As fixtures podem ser parametrizadas, e então são chamadas várias vezes, executando a cada vez o conjunto de testes dependentes, ou seja, os testes que dependem dessa fixture. A função da fixture acessa cada parâmetro por meio do objeto especial `request`.

### Como funciona

```python
@pytest.fixture(params=["valor1", "valor2"])   # [1] a lista de valores
def minha_fixture(request):
    return request.param                       # [2] o valor DA VEZ
```

Cada teste que pede `minha_fixture` roda **uma vez para cada item** de `params`.

### O exemplo do SMTP, explicado

A documentação parametriza a conexão SMTP com dois servidores:

```python
# content of conftest.py
@pytest.fixture(scope="module", params=["smtp.gmail.com", "mail.python.org"])  # [1] 2 servidores
def smtp_connection(request):
    smtp_connection = smtplib.SMTP(request.param, 587, timeout=5)   # [2] request.param = servidor da vez
    yield smtp_connection
    print(f"finalizing {smtp_connection}")                          # [3] teardown com print
    smtp_connection.close()
```

O `test_module.py` dela tem 2 testes (`test_ehlo` e `test_noop`), e cada um termina com `assert 0  # for demo purposes`, uma falha de propósito para mostrar a saída. Lendo a saída que você colou:

| Trecho | Significado |
|---|---|
| `FFFF` | 2 testes × 2 servidores = **4** execuções, todas falharam (por causa do `assert 0`) |
| `test_ehlo[smtp.gmail.com]` | O **id** entre colchetes diz qual parâmetro foi usado |
| A ordem: `test_ehlo[gmail]`, `test_noop[gmail]`, `test_ehlo[python.org]`, `test_noop[python.org]` | O pytest **agrupou** por servidor: tudo do gmail primeiro, depois tudo do python.org ([seção 20](#20-modularidade-e-agrupamento-automático)) |
| `smtp_connection = <smtplib.SMTP object at 0xdeadbeef0004>` | O mesmo endereço (`…0004`) nos dois testes do gmail = **a mesma conexão** (`scope="module"`) |
| `Captured stdout setup` / `finalizing <…0004>` no `test_ehlo[mail.python.org]` | O teardown do gmail rodou **durante o setup** do primeiro teste do python.org: antes de abrir a 2ª conexão, o pytest fechou a 1ª |
| `assert b"smtp.gmail.com" in msg` falhou no python.org | Esse `assert` foi escrito para o gmail. Com o outro servidor, a mensagem é outra. É um **teste mal escrito para parâmetros**, não um bug do servidor |
| `^^^^^^^^` embaixo do `assert 0` | ⚠️ Aparece na documentação, que foi gerada com Python e pytest mais novos. No Python 3.10 da prova, essa linha **não aparece** (conferido) |
| `Captured stdout teardown` | Saída de `print` feita durante o teardown |
| `b"..."` | *bytes*: texto cru, como chega pela rede |

### Exemplo que roda: a sua `validar_nome_pasta` do Dia 03

```python
import pytest

from validar import validar_nome_pasta                    # a sua função do desafio do Dia 03


@pytest.fixture(params=["docs", "Relatório", "minha pasta"],   # [1] 3 nomes válidos
                ids=["simples", "acento", "espaco"])           # [2] nomes curtos para os ids
def nome_valido(request):
    print(f"\n  request.param = {request.param!r}")
    return request.param                                       # [3]


def test_aceita(nome_valido):                                  # [4] roda 3 vezes
    assert validar_nome_pasta(nome_valido) == nome_valido


def test_nao_muda_tamanho(nome_valido):                        # [4] também roda 3 vezes
    assert len(validar_nome_pasta(nome_valido)) == len(nome_valido)
```

```text
test_nomes_param.py::test_aceita[simples] PASSED                         [ 16%]
test_nomes_param.py::test_aceita[acento] PASSED                          [ 33%]
test_nomes_param.py::test_aceita[espaco] PASSED                          [ 50%]
test_nomes_param.py::test_nao_muda_tamanho[simples] PASSED               [ 66%]
test_nomes_param.py::test_nao_muda_tamanho[acento] PASSED                [ 83%]
test_nomes_param.py::test_nao_muda_tamanho[espaco] PASSED                [100%]
```

**2 testes × 3 parâmetros = 6 execuções**, sem repetir nenhum `parametrize`. `{request.param!r}` mostra o valor com aspas (o `!r` usa o `repr`).

### `params` na fixture × `parametrize` no teste (Dia 03)

| | `@pytest.mark.parametrize` (Dia 03) | `@pytest.fixture(params=...)` (hoje) |
|---|---|---|
| Onde fica | Em cima de **um** teste | Na fixture |
| Vale para | Só aquele teste | **Todo** teste que pedir a fixture |
| Como o valor chega | Direto no parâmetro (`row`) | Por `request.param`, dentro da fixture |
| Uso típico | Linhas de CSV/JSON para um caso (DDT, como no D1) | "Rode **todos** estes testes contra o servidor A e contra o B" |

### `ids`: o nome entre colchetes

✏️ **Sua anotação:**
> O pytest gera uma string que representa o ID do teste para cada valor de uma fixture parametrizada. Esses IDs podem ser usados com `-k` para selecionar casos específicos e também identificam o caso quando um deles falha. Rodar o pytest com `--collect-only` exibe os IDs gerados. Números, strings, booleanos e `None` usam a representação de texto normal no ID. Para outros objetos, o pytest cria uma string com base no nome do argumento. Dá para personalizar com o argumento `ids`.

🔧 **Correção:** o seu texto dizia "`pytest -i` --collect-only". Não existe `-i`; foi o tradutor que misturou. O comando é só **`python -m pytest --collect-only`**.

```python
# content of test_ids.py
import pytest


@pytest.fixture(params=[0, 1], ids=["spam", "ham"])   # [1] ids como LISTA: um nome por valor, na ordem
def a(request):
    return request.param


def test_a(a):
    pass


def idfn(fixture_value):                              # [2] ids como FUNÇÃO: recebe o valor...
    if fixture_value == 0:
        return "eggs"                                 # [2] ...e devolve o nome
    else:
        return None                                   # [3] None = "use o id automático"


@pytest.fixture(params=[0, 1], ids=idfn)
def b(request):
    return request.param


def test_b(b):
    pass
```

```text
$ python -m pytest --collect-only test_ids.py
collected 4 items

<Module test_ids.py>
  <Function test_a[spam]>
  <Function test_a[ham]>
  <Function test_b[eggs]>
  <Function test_b[1]>
```

`test_b[1]`: a função devolveu `None` [3], então o pytest usou o próprio valor `1`.

⚠️ Na documentação, a saída começa com `<Dir fixtures.rst-237>`. Essa linha é do pytest 8 em diante. No 7.3.1 da prova, aparece direto o `<Module …>`.

### Marcas em parâmetros: `pytest.param`

✏️ **Sua anotação:**
> `pytest.param()` é usado para aplicar marcas a valores de fixtures parametrizadas, da mesma forma que no `@pytest.mark.parametrize`.

```python
@pytest.fixture(params=[0, 1, pytest.param(2, marks=pytest.mark.skip)])   # [1] o 2 vem marcado com skip
def data_set(request):
    return request.param


def test_data(data_set):
    pass
```

```text
test_fixture_marks.py::test_data[0] PASSED                               [ 33%]
test_fixture_marks.py::test_data[1] PASSED                               [ 66%]
test_fixture_marks.py::test_data[2] SKIPPED (unconditional skip)         [100%]
========================= 2 passed, 1 skipped in 0.01s =========================
```

É o mesmo `pytest.param(..., marks=pytest.mark.xfail)` do Dia 03 (`parametrize.md`), agora dentro de `params`.

---

## 20. Modularidade e agrupamento automático

✏️ **Sua observação:** *"Acho que não compreendi tão bem 'Use fixtures in classes and modules with usefixtures' e 'Automatic grouping of tests by fixture instances'."*

São três assuntos diferentes. O `usefixtures` está na [seção 21](#21-usefixtures).

🔧 **Correção:** nas suas anotações, o exemplo da classe `App` ficou embaixo do título "Automatic grouping…", mas ele é da seção anterior da documentação, **"Modularity: using fixtures from a fixture function"**. O exemplo do agrupamento é outro, com `modarg` e `otherarg`. Separei os dois abaixo.

### Modularidade: fixture usando fixture parametrizada

✏️ **Sua anotação:**
> As funções de fixture podem usar outras fixtures. Isso contribui para um design modular das suas fixtures e permite a reutilização de fixtures específicas do framework em diversos projetos.

A ideia: `app` pede `smtp_connection`. Como `smtp_connection` é **parametrizada**, `app` também vira, **sem saber**. Versão que roda, com endereços no lugar do SMTP:

```python
# conftest.py
@pytest.fixture(scope="module", params=["127.0.0.1:18600", "127.0.0.1:18601"])   # [1] parametrizada
def servidor(request):
    print(f"\n  >>> conecta em {request.param}")
    yield request.param
    print(f"\n  <<< desconecta de {request.param}")
```

```python
# test_appsetup.py
import pytest


class App:
    def __init__(self, servidor):
        self.servidor = servidor


@pytest.fixture(scope="module")
def app(servidor):                       # [2] app NÃO tem params, mas pede uma fixture que tem
    return App(servidor)


def test_servidor_existe(app):           # [3] o teste só pede app...
    assert app.servidor                  # [3] ...e mesmo assim roda 2 vezes
```

```text
test_appsetup.py::test_servidor_existe[127.0.0.1:18600]
  >>> conecta em 127.0.0.1:18600
PASSED
test_appsetup.py::test_servidor_existe[127.0.0.1:18601]
  <<< desconecta de 127.0.0.1:18600

  >>> conecta em 127.0.0.1:18601
PASSED
  <<< desconecta de 127.0.0.1:18601

============================== 2 passed in 0.01s ==============================
```

✏️ **Sua anotação:**
> Não é necessário que a fixture `app` esteja ciente da parametrização de `smtp_connection`, pois o pytest analisa completamente o grafo de dependências das fixtures.

**Grafo de dependências** = o "mapa" de quem pede quem: teste → `app` → `servidor`. O pytest vê que no fim da corrente existe um `params` e multiplica tudo o que depende dele.

### Agrupamento automático pelas instâncias da fixture

**A ideia, em uma frase:** 📘 o pytest tenta manter **o menor número possível de instâncias** de fixture vivas ao mesmo tempo. Para isso, ele **reordena** os testes e agrupa os que usam o mesmo parâmetro.

**Analogia de laboratório:** você tem um instrumento que precisa ser calibrado para a configuração A ou B, e calibrar demora. Você não alterna "mede em A, recalibra para B, mede em B, recalibra para A…". Você faz **todas** as medições em A, recalibra **uma vez** e faz todas em B. O pytest faz isso com fixtures `module` e `session` parametrizadas.

```python
import pytest


@pytest.fixture(scope="module", params=["mod1", "mod2"])   # [1] cara (module) e parametrizada
def modarg(request):
    param = request.param
    print("  SETUP modarg", param)
    yield param
    print("  TEARDOWN modarg", param)


@pytest.fixture(scope="function", params=[1, 2])           # [2] barata (function) e parametrizada
def otherarg(request):
    param = request.param
    print("  SETUP otherarg", param)
    yield param
    print("  TEARDOWN otherarg", param)


def test_0(otherarg):                                      # 2 execuções: [1] e [2] de otherarg
    print("  RUN test0 with otherarg", otherarg)


def test_1(modarg):                                        # 2 execuções: mod1 e mod2
    print("  RUN test1 with modarg", modarg)


def test_2(otherarg, modarg):                              # 4 execuções: 2 × 2
    print(f"  RUN test2 with otherarg {otherarg} and modarg {modarg}")
```

![Agrupamento automático: a ordem em que o pytest rodou](imagens/06_agrupamento_automatico.png)

Saída real (`python -m pytest -v -s test_module.py`):

```text
test_module.py::test_0[1]   SETUP otherarg 1
  RUN test0 with otherarg 1
PASSED  TEARDOWN otherarg 1

test_module.py::test_0[2]   SETUP otherarg 2
  RUN test0 with otherarg 2
PASSED  TEARDOWN otherarg 2

test_module.py::test_1[mod1]   SETUP modarg mod1          ← mod1 nasce
  RUN test1 with modarg mod1
PASSED
test_module.py::test_2[mod1-1]   SETUP otherarg 1         ← ainda mod1
  RUN test2 with otherarg 1 and modarg mod1
PASSED  TEARDOWN otherarg 1

test_module.py::test_2[mod1-2]   SETUP otherarg 2         ← ainda mod1
  RUN test2 with otherarg 2 and modarg mod1
PASSED  TEARDOWN otherarg 2

test_module.py::test_1[mod2]   TEARDOWN modarg mod1       ← mod1 morre ANTES de mod2 nascer
  SETUP modarg mod2
  RUN test1 with modarg mod2
PASSED
test_module.py::test_2[mod2-1]   SETUP otherarg 1
  RUN test2 with otherarg 1 and modarg mod2
PASSED  TEARDOWN otherarg 1

test_module.py::test_2[mod2-2]   SETUP otherarg 2
  RUN test2 with otherarg 2 and modarg mod2
PASSED  TEARDOWN otherarg 2
  TEARDOWN modarg mod2

============================== 8 passed in 0.01s ===============================
```

**Como ler:**

1. `test_2[mod1-1]`: o id junta os dois parâmetros com `-`, na ordem modarg-otherarg.
2. Repare que `test_2[mod1-…]` veio **antes** de `test_1[mod2]`. No arquivo, `test_1` está antes de `test_2`, mas o pytest preferiu terminar **tudo** o que usa `mod1`.
3. `SETUP modarg` apareceu **2 vezes** (mod1 e mod2), e nunca as duas instâncias estiveram vivas juntas.
4. `otherarg` (function) nasce e morre em cada teste. Para ela, a ordem não importa: é barata.

Isso é exatamente o que aconteceu na saída do SMTP parametrizado da [seção 19](#19-fixtures-parametrizadas).

---

## 21. usefixtures

✏️ **Sua anotação:**
> Às vezes, as funções de teste não precisam acessar diretamente um objeto de fixture. Por exemplo, os testes podem exigir que operem com um diretório vazio como diretório de trabalho atual, mas, fora isso, não se importam com o diretório concreto.

### A ideia

Um teste pode precisar de uma fixture por dois motivos:

1. **Pelo valor**: o teste **usa** o que ela devolve (`db`, `unique_name`).
2. **Só pelo efeito**: o teste precisa que ela **rode** (mudar de pasta, limpar o banco), mas nunca usa o valor.

Para o motivo 2, pôr a fixture como parâmetro funciona, mas deixa um parâmetro que ninguém usa. O `usefixtures` diz "rode esta fixture" **sem** parâmetro:

| Jeito | Escreve | Quando usar |
|---|---|---|
| Parâmetro | `def test_x(self, db):` | Precisa do **valor** |
| `usefixtures` | `@pytest.mark.usefixtures("cleandir")` em cima do teste ou da classe | Precisa só do **efeito**, em testes **escolhidos** |
| `autouse` | `@pytest.fixture(autouse=True)` na fixture | Precisa do efeito em **todos** os testes ao alcance (seção 10) |

### O exemplo comentado

**Diretório de trabalho atual** (*current working directory*, `cwd`) é a pasta "onde o programa está". Um `open("myfile", "w")` sem caminho cria o arquivo **nela**.

```python
# content of conftest.py
import os
import tempfile

import pytest


@pytest.fixture
def cleandir():
    with tempfile.TemporaryDirectory() as newpath:   # [1] cria uma pasta temporária VAZIA (some no fim do with)
        old_cwd = os.getcwd()                        # [2] guarda a pasta atual
        os.chdir(newpath)                            # [3] muda para a pasta vazia
        yield                                        # [4] não entrega nada: só o EFEITO importa
        os.chdir(old_cwd)                            # [2] volta para a pasta original ANTES de o with apagar a temporária
```

```python
# content of test_setenv.py
import os

import pytest


@pytest.mark.usefixtures("cleandir")                  # [5] vale para TODOS os métodos da classe
class TestDirectoryInit:
    def test_cwd_starts_empty(self):                  # [5] nenhum parâmetro cleandir...
        assert os.listdir(os.getcwd()) == []          # [3] ...mas a pasta atual está vazia
        with open("myfile", "w", encoding="utf-8") as f:
            f.write("hello")                          # suja a pasta DESTE teste

    def test_cwd_again_starts_empty(self):
        assert os.listdir(os.getcwd()) == []          # [1] pasta nova: o "myfile" do teste anterior não está aqui
```

**[2]** A ordem importa. 💬 No Windows, o sistema não deixa apagar a pasta que é a pasta atual de um programa. Por isso, primeiro se volta para a pasta original, e só depois o `with` apaga a temporária.

<table>
<tr>
<th>Sem o usefixtures</th>
<th>Com @pytest.mark.usefixtures("cleandir")</th>
</tr>
<tr>
<td>

```text
F
test_sem_usefixtures.py:6: AssertionError:
  assert ['test_setenv...tch_chdir.py'] == []
1 failed
```

A pasta atual era a pasta do projeto, cheia de arquivos.

</td>
<td>

```text
SETUP    F cleandir
...::test_cwd_starts_empty (fixtures used: cleandir).
TEARDOWN F cleandir
SETUP    F cleandir
...::test_cwd_again_starts_empty (fixtures used: cleandir).
TEARDOWN F cleandir
2 passed
```

</td>
</tr>
</table>

### Outros lugares para declarar

```python
@pytest.mark.usefixtures("cleandir", "anotherfixture")   # várias de uma vez
def test(): ...

pytestmark = pytest.mark.usefixtures("cleandir")         # no topo do arquivo: vale para o ARQUIVO todo
```

Para o projeto inteiro, no arquivo de configuração:

<table>
<tr>
<th>⚠️ Documentação nova (pytest 9): pytest.toml</th>
<th>✅ Prova (pytest 7.3.1): pytest.ini</th>
</tr>
<tr>
<td>

```toml
# content of pytest.toml
[pytest]
usefixtures = ["cleandir"]
```

**Testado no 7.3.1: ignorado.** O teste falhou como se não houvesse configuração.

</td>
<td>

```ini
# content of pytest.ini
[pytest]
usefixtures = cleandir
```

**Testado no 7.3.1: funciona.** `SETUP F cleandir` apareceu e o teste passou.

</td>
</tr>
</table>

### ⚠️ `usefixtures` em fixture não funciona

✏️ **Sua anotação:**
> `@pytest.mark.usefixtures` não pode ser usado em funções de fixture.

```python
@pytest.mark.usefixtures("my_other_fixture")   # ← não tem efeito em fixture
@pytest.fixture
def my_fixture_that_sadly_wont_use_my_other_fixture(): ...
```

📘 **Medido no 7.3.1:** não dá erro nenhum, e a `my_other_fixture` **simplesmente não roda**. A documentação nova diz que "é um erro" porque as versões novas avisam; a 7.3.1 fica em silêncio, o que é pior. Para uma fixture depender de outra, coloque a outra **como parâmetro** (seção 6).

### 💡 Uma solução mais simples que a da documentação

O pytest já traz o `monkeypatch`, uma fixture pronta que muda coisas **e desfaz sozinha** no fim do teste. Com ele e o `tmp_path`, o `cleandir` vira uma linha:

<table>
<tr>
<th>Documentação: fixture própria</th>
<th>Com as fixtures prontas</th>
</tr>
<tr>
<td>

```python
@pytest.fixture
def cleandir():
    with tempfile.TemporaryDirectory() as newpath:
        old_cwd = os.getcwd()
        os.chdir(newpath)
        yield
        os.chdir(old_cwd)
```

</td>
<td>

```python
def test_cwd_starts_empty(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # muda de pasta e volta no fim
    assert os.listdir(os.getcwd()) == []
```

</td>
</tr>
</table>

Testado: `2 passed`. O `monkeypatch` aparece em 5 casos do D1 (seção 24).

---

## 22. Arquivos temporários: tmp_path e tmpdir

### 22.1 O que é o `tmp_path`

✏️ **Sua anotação:**
> Pedir um diretório temporário exclusivo para testes funcionais: o pytest fornece fixtures prontas para pedir recursos, como um diretório exclusivo. No meu entendimento: cria um "cache" (cache só por ser temporário) para trabalhar com algo necessário no momento, como diretórios e pastas.

🔧 **Correção:** não é um **cache**. A palavra tem outro significado em computação, e a diferença importa:

| | Cache | `tmp_path` |
|---|---|---|
| Para que serve | Guardar um resultado para **reaproveitar** depois e não calcular de novo | Uma **pasta de rascunho**, só deste teste, para criar arquivos de verdade |
| É reaproveitado? | Sim, é a ideia | **Não**: cada teste recebe uma pasta nova e vazia |
| Exemplo no pytest | A pasta `.pytest_cache` (lembra quais testes falharam) | `C:\Users\Competidor\AppData\Local\Temp\pytest-of-Competidor\pytest-12\test_x0` |

Tirando a palavra "cache", o seu entendimento está certo: é um lugar temporário para trabalhar com pastas e arquivos **reais** sem sujar o projeto.

✏️ **Sua anotação:**
> Inclua o nome `tmp_path` na assinatura da função de teste, e o pytest buscará e chamará uma fábrica de fixtures para criar o recurso antes de executar a função de teste. Antes da execução, o pytest cria um diretório temporário exclusivo para cada invocação de teste.

A "fábrica de fixtures" do texto é o **`tmp_path_factory`** ([22.5](#225-tmp_path_factory-uma-pasta-para-a-sessão-inteira)). 📘 No código do pytest 7.3.1, o `tmp_path` pede o `tmp_path_factory` e cria a pasta com ele: é uma fixture pedindo fixture (seção 6). O valor é um objeto **`pathlib.Path`**, o mesmo `Path` do `Path(__file__).parent` do Dia 03.

### 22.2 "Explique o pytest abaixo": `test_needsfiles`

```python
def test_needsfiles(tmp_path):    # [1] pede a pasta temporária
    print(tmp_path)               # [2] mostra onde ela foi criada
    assert 0                      # [3] falha DE PROPÓSITO: é o jeito de ver a saída
```

Saída real no pytest 7.3.1 (`python -m pytest -q test_needsfiles.py`):

```text
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________________ test_needsfiles ________________________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-6/test_needsfiles0')

    def test_needsfiles(tmp_path):
        print(tmp_path)
>       assert 0
E       assert 0

test_needsfiles.py:3: AssertionError
----------------------------- Captured stdout call -----------------------------
/tmp/pytest-of-root/pytest-6/test_needsfiles0
=========================== short test summary info ============================
FAILED test_needsfiles.py::test_needsfiles - assert 0
1 failed in 0.02s
```

| Linha | O que significa |
|---|---|
| `F` e `[100%]` | 1 teste, falhou, 100% da coleta rodada |
| `test_needsfiles` (título) | Qual teste falhou |
| `tmp_path = PosixPath('…/pytest-6/test_needsfiles0')` | O pytest mostra o **valor de cada parâmetro** do teste que falhou. Aqui é a pasta criada |
| `PosixPath` | `Path` de Linux/macOS. **No seu Windows** aparece `WindowsPath('C:/Users/Competidor/AppData/Local/Temp/pytest-of-Competidor/pytest-N/test_needsfiles0')` |
| `pytest-6` | É a **6ª execução** do pytest nesta máquina. O número sobe a cada execução |
| `test_needsfiles0` | O nome do teste + um número para não repetir. O `0` é a primeira pasta com esse nome nesta execução |
| `>       assert 0` e `E       assert 0` | A linha que falhou: `0` é falso (seção 3) |
| `test_needsfiles.py:3: AssertionError` | Arquivo, linha 3, tipo do erro |
| `Captured stdout call` | O `print` [2] **capturado**. O pytest guarda tudo o que o teste imprime e só mostra **se o teste falhar** (ou com `-s`). `call` é a fase do **corpo** do teste: existem também `setup` e `teardown`, como na saída do SMTP da [seção 19](#19-fixtures-parametrizadas) |
| `FAILED test_needsfiles.py::test_needsfiles - assert 0` | O resumo: node id e motivo |

⚠️ **Por que a documentação usa `assert 0`?** Só para forçar a falha e mostrar a saída. Em teste de verdade, nunca.

### 22.3 "Explique a análise do pytest": `test_create_file`

```python
# content of test_tmp_path.py
CONTENT = "content"


def test_create_file(tmp_path):
    d = tmp_path / "sub"                                 # [1] "/" junta caminhos com pathlib: .../test_create_file0/sub
    d.mkdir()                                            # [1] cria a subpasta de verdade
    p = d / "hello.txt"                                  # [2] caminho do arquivo (ainda não existe)
    p.write_text(CONTENT, encoding="utf-8")              # [2] cria o arquivo e escreve
    assert p.read_text(encoding="utf-8") == CONTENT      # [3] lê de volta: o conteúdo bate
    assert len(list(tmp_path.iterdir())) == 1            # [4] a pasta do teste tem 1 item (a "sub")
    assert 0                                             # [5] falha de propósito, para ver a saída
```

Saída real completa (`python -m pytest test_tmp_path.py`):

```text
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-7.3.1, pluggy-1.7.0
rootdir: /home/claude/w/dia04/m_tmp
plugins: anyio-4.16.0
collected 1 item

test_tmp_path.py F                                                       [100%]

=================================== FAILURES ===================================
_______________________________ test_create_file _______________________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-7/test_create_file0')

    def test_create_file(tmp_path):
        d = tmp_path / "sub"
        d.mkdir()
        p = d / "hello.txt"
        p.write_text(CONTENT, encoding="utf-8")
        assert p.read_text(encoding="utf-8") == CONTENT
        assert len(list(tmp_path.iterdir())) == 1
>       assert 0
E       assert 0

test_tmp_path.py:12: AssertionError
=========================== short test summary info ============================
FAILED test_tmp_path.py::test_create_file - assert 0
============================== 1 failed in 0.03s ===============================
```

Sem o `-q`, aparece o **cabeçalho**:

| Linha | O que significa |
|---|---|
| `platform linux -- Python 3.10.20, pytest-7.3.1, pluggy-1.7.0` | Sistema e versões. **Confira sempre que é `pytest-7.3.1`** (na documentação aparece `pytest-9.x.y`) |
| `rootdir: …` | A pasta raiz que o pytest escolheu. É nela que ele procura o `pytest.ini` |
| `plugins: …` | Plugins instalados. No venv do D1 aparece o `allure-pytest` |
| `collected 1 item` | Quantos testes encontrou |
| `test_tmp_path.py F` | Um caractere por teste daquele arquivo |

E a parte da falha mostra o raciocínio do teste:

- **As linhas [1] a [4] passaram.** O `>` está no `assert 0`, a **última** linha. Os `assert` [3] e [4] deram verdadeiro: o arquivo foi criado, lido de volta, e a pasta tinha 1 item.
- **[4] dá `1`, e não `2`**, porque `iterdir()` só olha o primeiro nível: a pasta `sub`. O `hello.txt` está **dentro** da `sub`.
- A sua anotação já dizia isso: o teste seria aprovado, *"exceto pela última linha"*.

### 22.4 Onde a pasta fica e quanto tempo dura

✏️ **Sua anotação:**
> Por padrão, o pytest mantém os diretórios temporários das últimas 3 execuções. Execuções simultâneas da mesma função de teste são suportadas, configurando o diretório temporário base para ser único em cada execução simultânea.

📘 **A estrutura:**

```text
{temproot}/pytest-of-{user}/pytest-{num}/{testname}{n}/
```

| Pedaço | No seu Windows (normalmente) | Origem |
|---|---|---|
| `{temproot}` | `C:\Users\Competidor\AppData\Local\Temp` | A pasta temporária do sistema (`tempfile.gettempdir()`) |
| `{user}` | `Competidor` | O usuário que rodou os testes |
| `{num}` | `1`, `2`, `3`… | Sobe a cada execução do pytest |
| `{testname}{n}` | `test_create_file0` | Nome do teste + número |

📘 **Conferido no código do 7.3.1:** o nome do teste passa por uma limpeza. Todo caractere que não é letra, número ou `_` vira `_`, e o nome é cortado em 30 caracteres. Assim, `test_x[a-b]` vira a pasta `test_x_a_b_0`.

**As 3 últimas:** depois de várias execuções, só sobraram estas (saída real de `ls`):

```text
pytest-7
pytest-8
pytest-9
pytest-current
```

As mais antigas foram **apagadas sozinhas**. A quantidade é configurável (`tmp_path_retention_count`, detalhes no outro arquivo).

⚠️ **`--basetemp` apaga a pasta:** `python -m pytest --basetemp=minhapasta` usa `minhapasta/{testname}/` direto e guarda **só a última** execução. O próprio `--help` avisa: *"this directory is removed if it exists"*. **Nunca** aponte o `--basetemp` para uma pasta com arquivos seus.

### 22.5 `tmp_path_factory`: uma pasta para a sessão inteira

✏️ **Sua anotação:**
> O `tmp_path_factory` é uma fixture com escopo de sessão que pode ser usada para criar diretórios temporários a partir de qualquer outra fixture ou teste. Por exemplo, suponha que seu conjunto de testes precise de uma imagem grande em disco, gerada por código. Em vez de calcular a mesma imagem para cada teste que a utiliza com `tmp_path`, você pode gerá-la uma única vez por sessão para economizar tempo.

📘 Por que não dá para usar o `tmp_path` aqui: ele é `function`, e uma fixture `session` **não pode** pedir uma `function` (seção 11). O `tmp_path_factory` é `session`, então pode.

O exemplo da documentação usa `compute_expensive_image()` e `load_image()`, que não existem (são ilustração). Esta versão roda:

```python
# conftest.py
import pytest


@pytest.fixture(scope="session")                                # [1] uma vez para a execução inteira
def arquivo_grande(tmp_path_factory):                           # [2] a fábrica de pastas (session)
    print("\n  >>> gera 5 MB UMA vez para a sessão inteira")
    fn = tmp_path_factory.mktemp("data") / "grande.bin"         # [3] mktemp cria a pasta .../data0
    with open(fn, "wb") as f:
        f.truncate(5 * 1024 * 1024)                             # [4] deixa o arquivo com 5 MB sem escrever byte a byte
    return fn
```

```python
# test_factory_tmp.py
def test_upload_1(arquivo_grande):
    print(f"\n  usa {arquivo_grande}")
    assert arquivo_grande.stat().st_size == 5 * 1024 * 1024    # .stat().st_size = tamanho em bytes


def test_upload_2(arquivo_grande):
    print(f"\n  usa {arquivo_grande}")
    assert arquivo_grande.exists()
```

```text
  >>> gera 5 MB UMA vez para a sessão inteira

  usa /tmp/pytest-of-root/pytest-9/data0/grande.bin
.
  usa /tmp/pytest-of-root/pytest-9/data0/grande.bin
.
2 passed in 0.01s
```

Um só `>>> gera` e o **mesmo caminho** nos dois testes.

### 22.6 Sua dúvida: "consigo simular de tudo?"

✏️ **Sua pergunta:**
> Eu consigo simular de tudo? Imagens, vídeos, exe, qualquer tipo de mock em tamanho pode ser feito por aqui e será armazenado temporariamente?

**Resposta curta: sim para criar, mas não é simulação.** 📘 O `tmp_path` é uma pasta **real** no disco. Tudo o que você grava lá é um arquivo **de verdade**, só que apagado depois (mantido pelas 3 últimas execuções). Você pode gravar **quaisquer bytes**, com **qualquer nome** e **qualquer tamanho** que caiba no disco.

O que define o "tipo" de um arquivo:

| O sistema testado olha… | Para passar como esse tipo, basta… |
|---|---|
| A **extensão** do nome (`.png`, `.exe`) | Dar o nome certo |
| A **assinatura** (os primeiros bytes, chamados de *magic number*) | Gravar esses bytes no início |
| O **tamanho** | Gravar a quantidade certa de bytes |
| O **conteúdo inteiro** (abrir a imagem, tocar o vídeo) | Gerar um arquivo válido de verdade. Aí não basta inventar bytes |

Exemplos testados:

```python
PNG_ASSINATURA = b"\x89PNG\r\n\x1a\n"   # [1] os 8 bytes que todo PNG tem no início
EXE_ASSINATURA = b"MZ"                   # [1] os 2 bytes que todo .exe do Windows tem no início


def test_png_falso(tmp_path):
    img = tmp_path / "foto.png"
    img.write_bytes(PNG_ASSINATURA + b"\x00" * 100)      # [2] assinatura + 100 bytes zero
    assert img.read_bytes().startswith(PNG_ASSINATURA)
    assert img.stat().st_size == 108                     # [2] 8 + 100


def test_exe_falso(tmp_path):
    exe = tmp_path / "instalador.exe"
    exe.write_bytes(EXE_ASSINATURA + b"\x00" * 62)       # [3] só PARECE um .exe: não roda (e nunca rode)
    assert exe.suffix == ".exe"                          # .suffix = a extensão


def test_arquivo_de_1_mb(tmp_path):
    grande = tmp_path / "grande.bin"
    with open(grande, "wb") as f:
        f.truncate(1024 * 1024)                          # [4] 1 MB de uma vez
    assert grande.stat().st_size == 1_048_576            # 1_048_576: o "_" só facilita a leitura


def test_arquivo_vazio(tmp_path):
    vazio = tmp_path / "empty.txt"
    vazio.write_bytes(b"")                               # [5] zero bytes
    assert vazio.stat().st_size == 0
```

```text
....                                                                     [100%]
4 passed in 0.01s
```

**Onde isso entra na prova:** o `test_07` do D1 pede exatamente três arquivos assim: um normal, um com palavra sensível no **nome** e um **vazio** (0 byte, [5]). O `test_06` (*large_file_chunk_upload*) trata de arquivo grande: se ele precisar de um arquivo real, o jeito rápido é o [4].

💡 **Recomendação:** um vídeo de 2 GB "de verdade" quase nunca é necessário. Para testar **limite de tamanho**, o que importa é o número de bytes ([4]). Para testar **validação de tipo**, o que importa é o nome ou a assinatura ([1]).

### 22.7 ⚠️ `tmpdir`: o antigo, que CAI NA PROVA

✏️ **Sua anotação:**
> IMPORTANTE: as fixtures `tmpdir` e `tmpdir_factory` são semelhantes a `tmp_path` e `tmp_path_factory`, mas usam e retornam objetos `py.path.local` legados, em vez de objetos `pathlib.Path` padrão.

Você marcou como importante e acertou: 📘 o `test_07` do D1 já vem com `def test_07_file_upload_api_basic_check(self, base_url, tmpdir):` e dá a dica `tmpdir.join("normal.txt")` e `normal_file.write(b"x" * 16)`.

**Legado** = antigo, mantido só para não quebrar código velho. O `tmpdir` é a mesma pasta do `tmp_path`, mas embrulhada em outro tipo de objeto. Testado no 7.3.1:

```python
from pathlib import Path


def test_api_do_tmpdir(tmpdir, tmp_path):
    print("\n  type(tmpdir)       =", type(tmpdir))
    print("  type(tmp_path)     =", type(tmp_path))
    print("  mesma pasta?        ", Path(tmpdir) == tmp_path)    # [1] os dois apontam para o MESMO lugar

    normal_file = tmpdir.join("normal.txt")      # [2] .join = o "/" do pathlib
    normal_file.write(b"x" * 16)                 # [3] .write aceita bytes (ou str)
    empty_file = tmpdir.join("empty.txt")
    empty_file.write(b"")                        # [3] arquivo vazio
    sub = tmpdir.mkdir("sub")                    # [4] cria a subpasta E devolve o caminho dela

    print("  normal_file        =", normal_file)
    print("  str(normal_file)   =", str(normal_file))           # [5] o caminho como texto
    print("  .strpath           =", normal_file.strpath)        # [5] o mesmo, por atributo
    print("  .basename          =", normal_file.basename)       # só o nome do arquivo
    print("  .size()            =", normal_file.size())         # tamanho em bytes
    print("  .read()            =", normal_file.read())         # lê como texto
    print("  .read_binary()     =", normal_file.read_binary()[:4], "...")   # lê como bytes
    print("  empty .size()      =", empty_file.size())
    print("  .check(file=1)     =", normal_file.check(file=1))  # "existe e é arquivo?"
    print("  .listdir()         =", sorted(p.basename for p in tmpdir.listdir()))
    print("  sub                =", sub)
    with open(str(normal_file), "rb") as f:                     # [6] abrir para enviar: modo binário "rb"
        print("  open(str(...),'rb') lê", len(f.read()), "bytes")
    with normal_file.open("rb") as f:                           # [6] ou pelo próprio objeto
        print("  normal_file.open('rb') lê", len(f.read()), "bytes")
```

```text
  type(tmpdir)       = <class '_pytest._py.path.LocalPath'>
  type(tmp_path)     = <class 'pathlib.PosixPath'>
  mesma pasta?         True
  normal_file        = /tmp/pytest-of-root/pytest-10/test_api_do_tmpdir0/normal.txt
  str(normal_file)   = /tmp/pytest-of-root/pytest-10/test_api_do_tmpdir0/normal.txt
  .strpath           = /tmp/pytest-of-root/pytest-10/test_api_do_tmpdir0/normal.txt
  .basename          = normal.txt
  .size()            = 16
  .read()            = xxxxxxxxxxxxxxxx
  .read_binary()     = b'xxxx' ...
  empty .size()      = 0
  .check(file=1)     = True
  .listdir()         = ['empty.txt', 'normal.txt', 'sub']
  sub                = /tmp/pytest-of-root/pytest-10/test_api_do_tmpdir0/sub
  open(str(...),'rb') lê 16 bytes
  normal_file.open('rb') lê 16 bytes
.
1 passed in 0.00s
```

📘 No 7.3.1, o objeto é um `_pytest._py.path.LocalPath`: o pytest passou a trazer uma cópia interna do antigo pacote `py`. Funciona igual ao `py.path.local` da documentação.

**Tabela de tradução: `tmpdir` → `tmp_path`**

| Ação | `tmpdir` (legado, D1) | `tmp_path` (atual) |
|---|---|---|
| Juntar caminho | `tmpdir.join("a.txt")` | `tmp_path / "a.txt"` |
| Escrever texto | `.write("oi")` | `.write_text("oi", encoding="utf-8")` |
| Escrever bytes | `.write(b"oi")` | `.write_bytes(b"oi")` |
| Ler texto | `.read()` | `.read_text(encoding="utf-8")` |
| Ler bytes | `.read_binary()` | `.read_bytes()` |
| Criar subpasta | `tmpdir.mkdir("sub")` (devolve o caminho) | `(tmp_path / "sub").mkdir()` (devolve `None`) |
| Tamanho | `.size()` | `.stat().st_size` |
| Só o nome | `.basename` | `.name` |
| Existe? | `.check()` ou `.check(file=1)` | `.exists()` ou `.is_file()` |
| Caminho como texto | `str(x)` ou `x.strpath` | `str(x)` |
| Converter para `Path` | `Path(tmpdir)` | já é `Path` |

💡 **Recomendação:** no `test_07`, use o `tmpdir` porque a assinatura já pede. Em código seu, prefira o `tmp_path`. Se precisar de um `Path`, converta: `Path(tmpdir)`. Como **enviar** o arquivo pelo `requests` (o argumento `files=`) é parte da resolução do `test_07`: fica para quando você chegar nele. O que importa hoje é abrir em **modo binário** (`"rb"`, [6]), porque um upload manda bytes.

O `tmpdir_factory` e o resto dos detalhes legados estão no `Fora da prova - fixtures.md`.

---

## 23. Correções feitas no seu texto

### Conceito (🔧)

| Seção | Estava | Ficou | Por quê |
|---|---|---|---|
| 2 | `class testAlgo` | `class TestAlgo` | ⚠️ O pytest diferencia maiúsculas. **Testado:** `class testAlgo:` **não é coletada**; só a `TestAlgo` rodou |
| 3, 11 | "turma" | "classe" | Tradução automática de *class* |
| 5 | "captura o que retornarem (se houver algo errado)" | "(se retornarem algo)" | *if anything* = "se houver algo"; não fala de erro |
| 9 | "o teste append_first" | "a fixture append_first" | `append_first` é fixture |
| 11 | "dispositivo", "equipamento", "acessório", "recurso" | "fixture" | Tradução automática de *fixture* |
| 11 | `module` = "destruída no último teste da turma" | "no último teste do **módulo** (arquivo)" | A linha tinha sido copiada da `class` |
| 13 | "executa cada uma até que retorne ou **produza um erro**" / "cada uma que **gerou um erro**" | "até que retorne ou **faça `yield`**" / "cada uma que **fez `yield`**" | *yields* foi traduzido como "produz" e virou "erro" |
| 13 | "yield = substituto do return" | Entrega o valor **e** marca onde começa o teardown | O `return` não faz a segunda parte |
| 15 | "movendo-a para uma **função de teste** separada" | "para uma **fixture** separada" | A ação vai para outra fixture, não para outro teste |
| 16 | "recurso de uso automático" | "fixture `autouse`" | Tradução de *fixture* |
| 19 | "`pytest -i` --collect-only" | `python -m pytest --collect-only` | Não existe `-i` |
| 20 | Exemplo `App` sob "Automatic grouping" | Ele é de "Modularity" | Eram duas seções diferentes da documentação |
| 21 | `pytest.toml` | `pytest.ini` | **Testado:** o 7.3.1 ignora o `pytest.toml` |
| 21 | "usefixtures em fixture é um erro" | No 7.3.1, ele é **ignorado em silêncio** | Medido: não dá erro, e a outra fixture não roda |
| 22 | `tmp_path` "cria um cache" | Cria uma **pasta de rascunho real**, nova para cada teste | Cache é guardar para reaproveitar |

### Digitação

fluatuante → flutuante · omparar → comparar · `math.isclosee` → `math.isclose` e · herença → herança · integradados → integrados · requisião → requisição · aplcam → aplicam · orderF → order · execuçãi → execução · interfirá → interfira · propabilidade → probabilidade · desmonstagem → desmontagem · destrúido → destruído · introséctar → introspectar · últil → útil · paramertro → parâmetro · crias → criar · smultâneas → simultâneas · temporia → temporário · "Trata- tmp_path_factoryse" → "Trata-se do `tmp_path_factory`" · "funçõe sde" → "funções de" · ACho → Acho · "requests" (no exemplo da salada) → "requisita"

---

## 24. Lacunas para os próximos dias

💬 Itens que **apareceram no D1** enquanto eu conferia o projeto e que **não estão** nas anotações de hoje. Não expliquei aqui para não sair do escopo do dia:

| Lacuna | Onde aparece no D1 | Em uma linha |
|---|---|---|
| `monkeypatch` | `test_13`, `14`, `16`, `17` e `18` | Fixture pronta que troca um atributo, uma função ou uma variável **só durante o teste** e desfaz no fim |
| Classe que encapsula o `requests` | Comentário final do `conftest.py` | A classe com `__init__(self, base_url)` e um método por rota: usa o que você viu na seção 2 |
| `allure.step(...)` | Todos os testes | Divide o teste em passos para o relatório do Allure |
| `_load_batch_rows()` | `test_file_management.py` | Continua com `return []`, pendente do Dia 03 |

---

## 25. Teste rápido

Responda em voz alta **antes** de abrir as respostas.

1. O que o `self` recebe quando você escreve `bola.energia_cinetica()`?
2. Por que uma classe de teste **não** pode ter `__init__`? O que aparece na saída?
3. `class testUpload:` é coletada pelo pytest?
4. Um teste grava `self.x = 1`. O próximo teste da mesma classe enxerga `self.x`?
5. `0.1 + 0.2 == 0.3` é `True`? Como comparar?
6. A fixture quebrou antes do teste. Aparece `F` ou `E`?
7. A fixture `order` é pedida por outra fixture e pelo teste. Quantas vezes ela roda nesse teste?
8. Com `scope="class"`, quantas vezes a fixture roda para uma classe com 3 testes? E para 2 funções soltas, sem classe?
9. Uma fixture `session` pode pedir uma `function`? E o contrário?
10. Em que ordem roda o teardown de três fixtures montadas na ordem A, B, C?
11. A fixture quebrou **antes** do `yield`. O teardown dela roda? E o das outras?
12. Por que uma fixture por ação deixa menos rastro do que uma fixture que faz tudo?
13. O que uma fábrica como fixture devolve?
14. Qual a diferença entre `params=` na fixture e `@pytest.mark.parametrize`?
15. Quando usar `usefixtures` em vez de um parâmetro?
16. O `tmp_path` é um cache?
17. No `tmpdir`, qual é o equivalente de `tmp_path / "a.txt"`?
18. Por que abrir o arquivo com `"rb"` para um upload?

<details>
<summary>Respostas</summary>

1. O próprio objeto `bola`. O Python executa `Particula.energia_cinetica(bola)`.
2. Porque é o pytest que cria o objeto, sem argumentos. Aparece o aviso `cannot collect test class … because it has a __init__ constructor` e **0 testes** rodam.
3. Não. Precisa começar com `Test`, com T maiúsculo.
4. Não. Cada teste recebe um objeto novo da classe.
5. Não. Use `== pytest.approx(0.3)`.
6. `E` (ERROR), na seção `ERRORS`, com `ERROR at setup of…`.
7. Uma. Dentro do mesmo teste, o resultado fica em cache e todos recebem o mesmo objeto.
8. Uma para a classe. Para 2 funções soltas, uma para cada (medido no 7.3.1).
9. Não: dá `ScopeMismatch`. O contrário pode (ex.: `db` pede `db_engine`).
10. C, B, A: ordem inversa, como uma pilha.
11. O dela não, porque nunca chegou ao `yield`. O das outras que já chegaram, sim.
12. Porque só é desfeito o que chegou a ser feito. Na fixture única, uma falha no meio pula **toda** a limpeza.
13. Uma **função**, que o teste chama quantas vezes quiser.
14. `params` vale para todo teste que pede a fixture, e o valor chega por `request.param`. `parametrize` vale para um teste só.
15. Quando o teste precisa só do **efeito** da fixture, e não do valor.
16. Não. É uma pasta de rascunho real, nova para cada teste.
17. `tmpdir.join("a.txt")`.
18. Porque um upload envia **bytes**, e o modo `"rb"` lê o arquivo como bytes, sem converter texto.

</details>

---

## 26. Fontes

- **Projeto D1** (`Module D1/media-files/swt_project_md1_01/mock_cloud_drive/test`): `conftest.py`, `test_upload_download.py`, `test_file_management.py`, `test_resource_management.py` e `test_auxiliary_functions.py`.
- **Lista de Infraestrutura** (`0 - Documentação`): versões do Python, pytest, Selenium, Appium e requests.
- [pytest: How to use fixtures (documentação atual)](https://docs.pytest.org/en/stable/how-to/fixtures.html): o texto das suas anotações.
- [pytest 7.4: How to use fixtures](https://pytest.org/en/7.4.x/how-to/fixtures.html): a versão da documentação mais próxima da prova.
- [Ruff: pytest-fixture-finalizer-callback (PT021)](https://docs.astral.sh/ruff/rules/pytest-fixture-finalizer-callback): a regra que avisa sobre `addfinalizer` desnecessário.
- Código-fonte do pytest 7.3.1 (`_pytest/tmpdir.py` e `_pytest/python.py`): retenção de 3 execuções, nome da pasta cortado em 30 caracteres e padrões de coleta.

**Vídeo:** *Pytest: uma introdução*, Live de Python #167, do Eduardo Mendes (dunossauro), o mesmo autor do curso FastAPI do Zero. Está no canal [youtube.com/@dunossauro](https://youtube.com/@dunossauro), e os slides e o código ficam no repositório [github.com/dunossauro/live-de-python](https://github.com/dunossauro/live-de-python). É uma introdução geral ao pytest; não conferi o quanto ela cobre de fixtures.
