# Fora da prova: fixtures (Dia 04)

Complemento do `Introdução.md` desta pasta. Aqui está o que **não deve cair** na prova, mas apareceu nas suas anotações.

**Critério** 💬: entrou aqui o que não aparece no projeto D1 nem na Lista de Infraestrutura, ou o que é só um jeito alternativo de algo que o `yield` e as fixtures comuns já resolvem. Cada seção diz o porquê.

Mesmas regras do outro arquivo: código executado no **Python 3.10 + pytest 7.3.1**, saídas reais, comentários `# [n]` e as marcas 📘 fato, 💡 recomendação, 💬 opinião, ⚠️ pegadinha, ✏️ sua anotação e 🔧 correção.

## Sumário

1. [SMTP com smtplib e request.module](#1-smtp-com-smtplib-e-requestmodule)
2. [Dynamic scope](#2-dynamic-scope)
3. [addfinalizer: finalizadores direto no request](#3-addfinalizer-finalizadores-direto-no-request)
4. [Passar dados para a fixture com marcadores](#4-passar-dados-para-a-fixture-com-marcadores)
5. [Detalhes do tmp_path e do tmpdir legado](#5-detalhes-do-tmp_path-e-do-tmpdir-legado)
6. [Documentação nova × prova](#6-documentação-nova--prova)
7. [Fontes](#7-fontes)

---

## 1. SMTP com smtplib e request.module

**Por que está fora:** 📘 a Lista de Infraestrutura não tem servidor de e-mail, e o `smtp.gmail.com` exige internet. O conceito por trás dele, a conexão cara em `scope="module"`, está na seção 12 do `Introdução.md`, com um exemplo em SQLite.

### O código da documentação, comentado

✏️ **Sua anotação:**
> Usamos o atributo `request.module` para obter, opcionalmente, um atributo `smtpserver` do módulo de teste.

```python
# content of conftest.py
import smtplib

import pytest


@pytest.fixture(scope="module")                                      # [1] uma conexão por ARQUIVO de teste
def smtp_connection(request):                                        # [2] pede o request para saber quem chamou
    server = getattr(request.module, "smtpserver", "smtp.gmail.com") # [3] lê a variável smtpserver do arquivo que pediu;
                                                                     # [3] se o arquivo não tiver, usa "smtp.gmail.com"
    smtp_connection = smtplib.SMTP(server, 587, timeout=5)           # [4] conecta na porta 587, espera até 5 s
    yield smtp_connection
    print(f"finalizing {smtp_connection} ({server})")                # [5] teardown: avisa...
    smtp_connection.close()                                          # [5] ...e fecha a conexão
```

- **[3] `getattr(objeto, "nome", padrão)`** lê um atributo pelo nome em texto e devolve o `padrão` se ele não existir. `request.module` é o **arquivo `.py`** que pediu a fixture, visto como objeto.
- **[4]** A porta **587** é a de envio de e-mail com criptografia negociada. `timeout=5` impede que o teste fique travado se o servidor não responder.

```python
# content of test_anothersmtp.py
smtpserver = "mail.python.org"  # will be read by smtp fixture       # [3] a variável que a fixture procura


def test_showhelo(smtp_connection):
    assert 0, smtp_connection.helo()                                 # [6] assert com mensagem
```

### As saídas que você colou, explicadas

**Primeira:** `pytest -s -q --tb=no test_module.py`

```text
FFfinalizing <smtplib.SMTP object at 0xdeadbeef0002> (smtp.gmail.com)

========================= short test summary info ==========================
FAILED test_module.py::test_ehlo - assert 0
FAILED test_module.py::test_noop - assert 0
2 failed in 0.12s
```

| Trecho | Significado |
|---|---|
| `-s` | Sem captura: o `print` do teardown [5] sai **no meio** da linha de progresso, colado no `FF` |
| `--tb=no` | Sem traceback: só o resumo no fim |
| `(smtp.gmail.com)` | O `test_module.py` não tem `smtpserver`, então valeu o padrão do `getattr` [3] |
| `0xdeadbeef0002` | Endereço fictício: a documentação troca os endereços reais por esse texto |

**Segunda:** `pytest -qq --tb=short test_anothersmtp.py`

```text
F                                                                    [100%]
================================= FAILURES =================================
______________________________ test_showhelo _______________________________
test_anothersmtp.py:6: in test_showhelo
    assert 0, smtp_connection.helo()
E   AssertionError: (250, b'mail.python.org')
E   assert 0
------------------------- Captured stdout teardown -------------------------
finalizing <smtplib.SMTP object at 0xdeadbeef0003> (mail.python.org)
```

| Trecho | Significado |
|---|---|
| `-qq` | Ainda mais curto que `-q` |
| `--tb=short` | Traceback curto: arquivo, linha e o código, sem o corpo inteiro do teste |
| `assert 0, smtp_connection.helo()` [6] | `assert condição, mensagem`: se a condição for falsa, a **mensagem** aparece no erro. É um truque para **mostrar** o valor de `helo()` |
| `AssertionError: (250, b'mail.python.org')` | A mensagem: `helo()` devolveu uma tupla. **250** é o código SMTP de "OK" (como o 200 do HTTP), e `b'mail.python.org'` é o nome do servidor em *bytes* |
| `Captured stdout teardown` | O `print` [5] aconteceu na fase de **teardown** |
| `(mail.python.org)` | Agora valeu a variável `smtpserver` do arquivo [3] |

✏️ **Sua anotação:**
> Voilà! A função de fixture `smtp_connection` identificou o nome do nosso servidor de e-mail no namespace do módulo.

**Namespace** é o conjunto de nomes definidos em um lugar. O "namespace do módulo" são as variáveis, funções e classes definidas no topo do arquivo.

### Versão que roda sem internet

O mesmo `request.module`, trocando a conexão por um texto:

```python
# conftest.py
import pytest


@pytest.fixture(scope="module")
def servidor(request):
    server = getattr(request.module, "smtpserver", "smtp.gmail.com")    # [1] lê do arquivo que pediu
    print(f"\n  >>> conecta em {server} (módulo {request.module.__name__})")
    yield server
    print(f"\n  <<< finalizing ({server})")
```

```python
# test_padrao.py: sem smtpserver
def test_usa_padrao(servidor):
    assert servidor == "smtp.gmail.com"

# test_anothersmtp.py: com smtpserver
smtpserver = "mail.python.org"

def test_showhelo(servidor):
    assert servidor == "mail.python.org"
```

```text
  >>> conecta em mail.python.org (módulo test_anothersmtp)
.
  <<< finalizing (mail.python.org)

  >>> conecta em smtp.gmail.com (módulo test_padrao)
.
  <<< finalizing (smtp.gmail.com)

2 passed in 0.00s
```

💬 **Opinião técnica:** esse jeito de configurar (uma variável "mágica" no arquivo que a fixture lê escondido) é difícil de descobrir lendo o teste. Para passar dados para uma fixture, `params` ou uma fixture sobrescrita no `conftest.py` mais próximo são mais claros.

---

## 2. Dynamic scope

**Por que está fora:** 💬 no D1, os escopos já vêm **fixos** no `conftest.py`. Você não vai precisar trocar o escopo pela linha de comando.

✏️ **Sua anotação:**
> Em certos casos, pode ser preciso alterar o escopo da fixture sem alterar o código. Para isso, passa-se uma **função** para o `scope`. A função deve retornar uma string com um escopo válido e é executada uma única vez, quando a fixture é definida. Ela é chamada com dois argumentos nomeados: `fixture_name` e `config`. Isso pode ser especialmente útil com recursos que precisam de tempo para configuração, como a criação de um contêiner Docker.

**Contêiner Docker** é um "mini computador" isolado que roda um programa (um banco, uma API). Subir um contêiner leva segundos, por isso é caro.

O exemplo da documentação usa a opção `--keep-containers`, mas **não mostra** onde ela é criada. Sem criá-la, o `pytest --keep-containers` dá erro de opção desconhecida. Versão completa que roda:

```python
# conftest.py
import pytest


def pytest_addoption(parser):                                   # [1] HOOK: cria uma opção nova para a linha de comando
    parser.addoption("--keep-containers", action="store_true", default=False,
                     help="reaproveita o recurso caro durante a sessão inteira")
                                                                # [1] store_true: a opção vale True se for digitada


def determine_scope(fixture_name, config):                      # [2] o pytest chama com esses dois argumentos
    if config.getoption("--keep-containers", None):             # [1] lê a opção criada em [1]
        return "session"                                        # [2] com a opção: 1 contêiner para tudo
    return "function"                                           # [2] sem a opção: 1 contêiner por teste


@pytest.fixture(scope=determine_scope)                          # [2] a FUNÇÃO, sem parênteses, no lugar do texto
def docker_container():
    print("\n  >>> sobe o contêiner (caro)")
    yield "contêiner"                                           # no exemplo real: yield spawn_container()
    print("\n  <<< derruba o contêiner")
```

```python
# test_dyn.py
def test_1(docker_container):
    pass

def test_2(docker_container):
    pass
```

<table>
<tr>
<th>python -m pytest -q --setup-show test_dyn.py</th>
<th>... --keep-containers</th>
</tr>
<tr>
<td>

```text
SETUP    F docker_container
test_dyn.py::test_1
TEARDOWN F docker_container
SETUP    F docker_container
test_dyn.py::test_2
TEARDOWN F docker_container
2 passed
```

</td>
<td>

```text
SETUP    S docker_container
test_dyn.py::test_1
test_dyn.py::test_2
TEARDOWN S docker_container
2 passed
```

</td>
</tr>
</table>

(encurtado)

Mesmo código, letra **F** (function) sem a opção e **S** (session) com ela.

---

## 3. addfinalizer: finalizadores direto no request

✏️ **Sua pergunta:** *"Já sabendo yield, seria necessário aprender isso? Se sim, explique o que é, o funcionamento e o código."*

**Por que está fora:** 💬 para **escrever** código na prova, o `yield` basta, e o D1 só usa `yield`. 📘 O Ruff tem até uma regra, a **PT021**, que aponta `request.addfinalizer` desnecessário. Mesmo assim, vale **entender**, para reconhecer em código antigo.

### O que é

Em vez de escrever o teardown **depois do `yield`**, você escreve o teardown numa **função** e a **registra** no `request` com `request.addfinalizer(funcao)`. O pytest guarda essa função e a chama quando a fixture for desmontada. A fixture volta a usar `return`.

<table>
<tr>
<th>Com yield (o que você já sabe)</th>
<th>Com addfinalizer</th>
</tr>
<tr>
<td>

```python
@pytest.fixture
def receiving_user(mail_admin):
    user = mail_admin.create_user()
    yield user
    mail_admin.delete_user(user)
```

</td>
<td>

```python
@pytest.fixture
def receiving_user(mail_admin, request):
    user = mail_admin.create_user()

    def delete_user():
        mail_admin.delete_user(user)

    request.addfinalizer(delete_user)
    return user
```

</td>
</tr>
</table>

### O exemplo da documentação, comentado

```python
from emaillib import Email, MailAdminClient

import pytest


@pytest.fixture
def mail_admin():
    return MailAdminClient()


@pytest.fixture
def sending_user(mail_admin):
    user = mail_admin.create_user()
    yield user                                     # [1] dá para misturar: esta usa yield...
    mail_admin.delete_user(user)


@pytest.fixture
def receiving_user(mail_admin, request):           # [2] ...e esta usa addfinalizer: pede o request
    user = mail_admin.create_user()                # [3] a AÇÃO primeiro

    def delete_user():                             # [4] função interna: "lembra" do user e do mail_admin
        mail_admin.delete_user(user)

    request.addfinalizer(delete_user)              # [3] registra a limpeza DEPOIS da ação dar certo
    return user                                    # [2] return, não yield


@pytest.fixture
def email(sending_user, receiving_user, request):
    _email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(_email, receiving_user)    # [3] a ação

    def empty_mailbox():
        receiving_user.clear_mailbox()

    request.addfinalizer(empty_mailbox)                # [3] a limpeza da ação
    return _email


def test_email_received(receiving_user, email):
    assert email in receiving_user.inbox
```

Saída real (`-q -s --setup-show`, com `print` nas limpezas do `emaillib.py`):

```text
        SETUP    F mail_admin
        SETUP    F receiving_user (fixtures used: mail_admin)
        SETUP    F sending_user (fixtures used: mail_admin)
        SETUP    F email (fixtures used: receiving_user, sending_user)
        test_addfinalizer_email.py::test_email_received (fixtures used: email, mail_admin, receiving_user, request, sending_user).  finalizer: esvazia caixa
        TEARDOWN F email  finalizer: apaga usuário
        TEARDOWN F sending_user  finalizer: apaga usuário
        TEARDOWN F receiving_user
        TEARDOWN F mail_admin
1 passed in 0.00s
```

O `-s` mistura os `print`s com as linhas do `--setup-show`, mas a ordem aparece: **esvazia a caixa** (finalizador do `email`), **apaga** um usuário, **apaga** o outro. Repare no `request` em `fixtures used`: ele é uma fixture como as outras.

### ⚠️ A regra de ouro: registre DEPOIS da ação

📘 Depois de registrado, o finalizador **vai rodar** no teardown, mesmo que a fixture quebre logo depois do registro. Por isso, registre o finalizador **depois** que a ação deu certo. Teste real com o registro **antes**:

```python
@pytest.fixture
def registra_cedo(request):
    request.addfinalizer(lambda: print("\n  finalizer rodou mesmo com o setup quebrado"))  # [1] registrado ANTES
    raise RuntimeError("setup quebrou depois do addfinalizer")                           # [2] e o setup quebra


@pytest.fixture
def yield_quebrado():
    raise RuntimeError("setup quebrou antes do yield")
    yield
    print("nunca roda")
```

```text
E
  finalizer rodou mesmo com o setup quebrado
E
ERROR test_finalizer_antes.py::test_a - RuntimeError: setup quebrou depois do...
ERROR test_finalizer_antes.py::test_b - RuntimeError: setup quebrou antes do ...
2 errors in 0.01s
```

**A diferença que pode ser útil:** com `yield`, quebrar antes do `yield` **pula** a limpeza. Com `addfinalizer`, o que foi registrado **roda**. Se a fixture registrasse "apagar usuário" antes de criá-lo, o finalizador tentaria apagar um usuário que **não existe**. Daí a regra: ação → registro.

`lambda` é uma função de uma linha sem nome: `lambda: print("x")` é o mesmo que um `def f(): print("x")`.

### A ordem: LIFO nos dois casos

📘 **LIFO** (*last in, first out*, o último a entrar é o primeiro a sair):

```python
from functools import partial

import pytest


@pytest.fixture
def fix_w_yield1():
    yield
    print("after_yield_1")


@pytest.fixture
def fix_w_yield2():
    yield
    print("after_yield_2")


def test_bar(fix_w_yield1, fix_w_yield2):       # [1] montadas na ordem 1, 2
    print("test_bar")


@pytest.fixture
def fix_w_finalizers(request):
    request.addfinalizer(partial(print, "finalizer_2"))   # [2] registrado primeiro
    request.addfinalizer(partial(print, "finalizer_1"))   # [2] registrado por último


def test_baz(fix_w_finalizers):
    print("test_baz")
```

```text
test_bar
.after_yield_2
after_yield_1
test_baz
.finalizer_1
finalizer_2
```

- **[1]** Montadas 1, 2 → desmontadas **2, 1**.
- **[2]** Registrados `_2`, `_1` → rodam **`_1`, `_2`**: o último registrado roda primeiro.
- `partial(print, "finalizer_2")` cria uma função que, quando chamada, faz `print("finalizer_2")`.

### Uso dentro do próprio teste

O `request` também pode ser pedido por um **teste**, para registrar uma limpeza só daquele teste:

```python
def test_foo(request):
    # arrange: prepara algo só para este teste
    request.addfinalizer(lambda: ...)   # limpa esse estado no fim
    # act
    # assert
```

Esse uso foi lembrado por um dos desenvolvedores do pytest na lista de e-mails do projeto (2017). 💬 Hoje, uma fixture com `yield` resolve o mesmo caso de forma mais legível.

---

## 4. Passar dados para a fixture com marcadores

**Por que está fora:** 💬 o D1 passa dados com `parametrize` e `row` (DDT). Marcadores personalizados não aparecem nele.

✏️ **Sua anotação:**
> Usando o objeto `request`, uma fixture também pode acessar os marcadores aplicados a uma função de teste. Isso pode ser útil para passar dados de um teste para uma fixture.

```python
import pytest


@pytest.fixture
def fixt(request):
    marker = request.node.get_closest_marker("fixt_data")   # [1] procura o marcador fixt_data no teste
    if marker is None:                                       # [2] o teste não tem o marcador
        # Handle missing marker in some way...
        data = None
    else:
        data = marker.args[0]                                # [3] .args = os argumentos do marcador: (42,)

    # Do something with the data
    return data


@pytest.mark.fixt_data(42)                                   # [3] o teste "manda" 42 para a fixture
def test_fixt(fixt):
    assert fixt == 42


def test_sem_marcador(fixt):                                 # [2]
    assert fixt is None
```

**Get closest marker** = "pegue o marcador mais próximo": se ele estiver no teste, na classe e no arquivo, vale o do teste.

```text
..                                                                       [100%]
=============================== warnings summary ===============================
test_marker.py:17
  PytestUnknownMarkWarning: Unknown pytest.mark.fixt_data - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    @pytest.mark.fixt_data(42)
2 passed, 1 warning in 0.00s
```

⚠️ **O aviso:** marcador inventado precisa ser **registrado**, senão o pytest desconfia de erro de digitação. No `pytest.ini`:

```ini
[pytest]
markers =
    fixt_data(valor): entrega um valor para a fixture fixt
```

Com o registro: `2 passed in 0.00s`, sem aviso.

---

## 5. Detalhes do tmp_path e do tmpdir legado

### `tmpdir_factory`

📘 É o `tmp_path_factory` antigo, com `py.path.local` no lugar de `Path`. Uso: `tmpdir_factory.mktemp("data").join("img.png")`. 💡 Em código novo, use o `tmp_path_factory`. O D1 não pede o `tmpdir_factory`.

### Configurar quantas pastas ficam

📘 Existe no 7.3.1 (conferido no `--help` e no código), configurado no `pytest.ini`:

```ini
[pytest]
# quantas execuções manter (padrão: 3)
tmp_path_retention_count = 3
# all (padrão), failed (só as de testes que falharam) ou none
tmp_path_retention_policy = all
```

### Mudar a pasta raiz: `PYTEST_DEBUG_TEMPROOT`

✏️ **Sua anotação:**
> `{temproot}` é o diretório temporário do sistema, conforme determinado por `tempfile.gettempdir()`. Ele pode ser substituído pela variável de ambiente `PYTEST_DEBUG_TEMPROOT`.

**Variável de ambiente** é um valor guardado no sistema operacional que os programas podem ler. No CMD do Windows: `set PYTEST_DEBUG_TEMPROOT=C:\temp_testes` antes do `python -m pytest`. O `DEBUG` no nome mostra que é para **depuração**.

### `--basetemp`

✏️ **Sua anotação:**
> Quando a opção `--basetemp` é usada (por exemplo, `pytest --basetemp=mydir`), ela é usada diretamente como diretório temporário base: `{basetemp}/{testname}/`. Nesse caso, não há retenção: apenas os resultados da execução mais recente são mantidos.

⚠️ E o `--help` do 7.3.1 completa: *"Warning: this directory is removed if it exists"*. A pasta é **apagada** antes de cada execução.

---

## 6. Documentação nova × prova

A documentação que você copiou é a do **pytest 9**. Tudo abaixo foi conferido no **7.3.1**:

| Na documentação | No 7.3.1 da prova |
|---|---|
| `platform linux -- Python 3.x.y, pytest-9.x.y` | `pytest-7.3.1` (confira sempre essa linha) |
| Configuração em `pytest.toml` | **Ignorado.** Use `pytest.ini` |
| `--collect-only` começa com `<Dir …>` | Começa direto em `<Module …>` |
| Linha `^^^^^^^^` embaixo do código que falhou | Não aparece no Python 3.10 |
| `@pytest.mark.usefixtures` em fixture "é um erro" | Não dá erro: é **ignorado em silêncio** |
| `tmpdir` devolve `py.path.local` | Devolve `_pytest._py.path.LocalPath`, a cópia interna equivalente |

---

## 7. Fontes

- [pytest: How to use fixtures (documentação atual)](https://docs.pytest.org/en/stable/how-to/fixtures.html) e [versão 7.4](https://pytest.org/en/7.4.x/how-to/fixtures.html).
- [Ruff: pytest-fixture-finalizer-callback (PT021)](https://docs.astral.sh/ruff/rules/pytest-fixture-finalizer-callback).
- [Lista de e-mails pytest-dev (dez/2017): finalizers × yield](https://www.python.org/pipermail/pytest-dev/2017-December/004305.html): o uso de `request.addfinalizer` dentro do teste.
- Código-fonte do pytest 7.3.1: `_pytest/tmpdir.py` (retenção e `PYTEST_DEBUG_TEMPROOT`).
- Lista de Infraestrutura da modalidade 11 (`0 - Documentação`).
