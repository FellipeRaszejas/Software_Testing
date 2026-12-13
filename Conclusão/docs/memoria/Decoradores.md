# Decoradores em Python

Este guia constrói o conceito de decorador em quatro degraus: função como objeto, função que recebe função, função que devolve função e, por fim, o decorador. Depois mostra `*args`/`**kwargs`, introspecção com `functools.wraps`, decoradores que recebem parâmetros e onde tudo isso aparece em testes de software.

## Sumário

1. [Por que decoradores parecem difíceis](#1-por-que-decoradores-parecem-difíceis)
2. [Degrau 1: função é um objeto](#2-degrau-1-função-é-um-objeto)
3. [Degrau 2 e 3: função que recebe e função que devolve função](#3-degrau-2-e-3-função-que-recebe-e-função-que-devolve-função)
4. [Degrau 4: o decorador](#4-degrau-4-o-decorador)
5. [*args e **kwargs: repassar argumentos](#5-args-e-kwargs-repassar-argumentos)
6. [Introspecção e functools.wraps](#6-introspecção-e-functoolswraps)
7. [Decorador com os próprios parâmetros](#7-decorador-com-os-próprios-parâmetros)
8. [Correção das anotações da aula](#8-correção-das-anotações-da-aula)
9. [Decoradores em testes de software](#9-decoradores-em-testes-de-software)
10. [Comparação com Java](#10-comparação-com-java)
11. [Tabela-resumo](#11-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Cada arquivo lista o significado dos seus marcadores no cabeçalho.

---

## 1. Por que decoradores parecem difíceis

Um decorador junta **três ideias ao mesmo tempo**, e o `@` esconde todas elas numa linha:

1. uma função pode ser guardada e passada como valor;
2. uma função pode receber outra função como parâmetro;
3. uma função pode criar e devolver outra função, que "lembra" das variáveis de onde foi criada (*closure*).

Se uma dessas três não estiver firme, o decorador não faz sentido. Por isso o guia sobe um degrau de cada vez.

**Exemplo cotidiano:** um embrulho de presente. O presente (a função original) não muda. O embrulho acrescenta algo **antes** (o papel que você rasga) e **depois** (o cartão que você lê ao final). Quem recebe continua ganhando o mesmo presente, só que embrulhado. O decorador é a pessoa que embrulha: recebe o presente e devolve o presente embrulhado.

---

## 2. Degrau 1: função é um objeto

Em Python, funções são **objetos de primeira classe** (*first-class objects*): podem ser guardadas em variáveis, colocadas em listas, passadas como argumento e devolvidas por outras funções, como um número ou uma string.

A diferença mais importante deste guia é a dos **parênteses**:

| Escrita | O que é | Analogia |
|---|---|---|
| `mensagem` | O **objeto** função, sem executar | A receita do bolo |
| `mensagem("Ana")` | A **chamada**: executa e entrega o resultado | O bolo pronto |

```python
apelido = mensagem          # guarda a função, não executa
apelido("Ana")              # agora executa
```

`callable(x)` responde se `x` pode ser chamado com `()`.

---

## 3. Degrau 2 e 3: função que recebe e função que devolve função

Arquivo: [`funcoes-primeira-classe.py`](funcoes-primeira-classe.py)

```python
# Funções como objetos de primeira classe: a base para entender decoradores.
# Marcadores de tema nos comentários:
#   [1] função guardada em variável (sem parênteses = o objeto; com parênteses = a chamada)
#   [2] função que RECEBE outra função (executar)
#   [3] função que DEVOLVE outra função (closure)
import io
from contextlib import redirect_stdout


def mensagem(nome):
    print("executando mensagem")
    return f"oi {nome}"


def mensagem_longa(nome):
    print("executando mensagem longa")
    return f"Olá tudo bem com você {nome}?"


# [2] funcao é um parâmetro como outro qualquer; o valor recebido é uma função
def executar(funcao, nome):
    print("executando executar")
    return funcao(nome)  # [1] aqui sim, com parênteses: chama a função recebida


# [3] criar_saudacao fabrica e devolve uma função nova
def criar_saudacao(saudacao):
    def saudar(nome):
        # saudar "lembra" de saudacao mesmo depois de criar_saudacao terminar
        return f"{saudacao}, {nome}!"

    return saudar  # [1] sem parênteses: devolve a função, não o resultado dela


# ---------------------------- Uso ----------------------------

print(executar(mensagem, "teste"))
print(executar(mensagem_longa, "raszejas"))

# --------------------------- Testes --------------------------

# [1] Sem parênteses é o objeto função; dá para guardar em outra variável
apelido = mensagem
assert apelido is mensagem
assert callable(apelido)  # callable: "pode ser chamado com ()"
assert type(mensagem).__name__ == "function"

# [2] Captura o que foi impresso para verificar a ORDEM das mensagens
saida = io.StringIO()
with redirect_stdout(saida):
    resultado = executar(mensagem, "teste")
assert resultado == "oi teste"
assert saida.getvalue().splitlines() == ["executando executar", "executando mensagem"]

# [2] Funções podem ir em listas e ser trocadas sem mudar executar()
with redirect_stdout(io.StringIO()):  # descarta os prints
    respostas = [executar(f, "Ana") for f in [mensagem, mensagem_longa]]
assert respostas == ["oi Ana", "Olá tudo bem com você Ana?"]

# [3] Cada função fabricada guarda a sua própria saudacao
bom_dia = criar_saudacao("Bom dia")
boa_noite = criar_saudacao("Boa noite")
assert bom_dia("Ana") == "Bom dia, Ana!"
assert boa_noite("Ana") == "Boa noite, Ana!"
assert bom_dia.__closure__[0].cell_contents == "Bom dia"  # onde o valor fica guardado

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
executando executar
executando mensagem
oi teste
executando executar
executando mensagem longa
Olá tudo bem com você raszejas?
Todos os asserts passaram.
```

### 3.1 Passo a passo de `print(executar(mensagem, "teste"))`

O Python resolve de dentro para fora:

| Passo | O que acontece | Impresso |
|---|---|---|
| 1 | `executar` é chamada com `funcao = mensagem` (o objeto, sem executar) e `nome = "teste"` | — |
| 2 | Primeira linha de `executar` | `executando executar` |
| 3 | `funcao(nome)` vira `mensagem("teste")`, que começa a executar | `executando mensagem` |
| 4 | `mensagem` retorna `"oi teste"`, e `executar` repassa esse retorno | — |
| 5 | O `print` de fora imprime o retorno | `oi teste` |

Por isso `executando executar` aparece **antes** de `executando mensagem`: a função de fora começa primeiro.

### 3.2 Closure

**Closure** (fechamento) é uma função interna que "lembra" das variáveis da função onde foi criada, mesmo depois que essa função terminou. Em `criar_saudacao("Bom dia")`, a função `saudar` é devolvida carregando `saudacao = "Bom dia"` junto. O teste com `__closure__` mostra onde esse valor fica guardado.

**Exemplo cotidiano:** uma marmita etiquetada. A cozinha (a função de fora) fecha às 14h, mas cada marmita entregue continua carregando o que foi colocado nela.

| Degrau | Exemplo | O que prova |
|---|---|---|
| 1. Função como objeto | `apelido = mensagem` | Função pode ser guardada |
| 2. Recebe função | `executar(mensagem, "teste")` | Função pode ser argumento |
| 3. Devolve função | `criar_saudacao("Bom dia")` | Função pode ser retorno e carregar dados (closure) |

---

## 4. Degrau 4: o decorador

**Decorador** é uma função que **recebe uma função** (degrau 2) e **devolve outra função** (degrau 3), que envolve a original para acrescentar comportamento antes e/ou depois, sem alterar o código dela.

O `@` é apenas um atalho (*syntactic sugar*, "açúcar sintático"). Estas duas formas são **idênticas**:

```python
@meu_decorador
def ola_mundo():
    ...
```

```python
def ola_mundo():
    ...

ola_mundo = meu_decorador(ola_mundo)
```

Ou seja: o nome `ola_mundo` passa a apontar para o **envelope**, e o envelope guarda a função original dentro dele (closure).

Arquivo: [`decorador-basico.py`](decorador-basico.py)

```python
# Decorador: função que recebe uma função e devolve outra que a "envolve".
# Marcadores de tema nos comentários:
#   [1] definição do decorador (recebe funcao, devolve envelope)
#   [2] *args e **kwargs: repassam qualquer argumento para a função original
#   [3] o @ é só um atalho para: funcao = decorador(funcao)
import io
from contextlib import redirect_stdout


# [1] O decorador precisa existir ANTES de ser usado com @
def meu_decorador(funcao):
    # [1] envelope substitui a função original; funcao fica guardada (closure)
    def envelope(*args, **kwargs):  # [2] aceita qualquer argumento
        print("Faz algo antes de executar a função.")
        resultado = funcao(*args, **kwargs)  # [2] repassa tudo, sem alterar
        print("Faz algo depois de executar a função.")
        return resultado  # sem este return, quem chama recebe None

    return envelope  # [1] devolve a função, sem chamar


# [3] Com o atalho @
@meu_decorador
def ola_mundo():
    print("Olá mundo!")
    return "OK"


# [2] Função com argumentos posicionais e nomeados
@meu_decorador
def somar(a, b, *, arredondar=False):
    total = a + b
    return round(total) if arredondar else total


# [3] Sem o atalho: exatamente o que o @ faz por baixo
def ola_mundo_manual():
    print("Olá mundo!")
    return "OK"


ola_mundo_manual = meu_decorador(ola_mundo_manual)


# ---------------------------- Uso ----------------------------

retorno = ola_mundo()

# --------------------------- Testes --------------------------

assert retorno == "OK"

# [1] A ordem: antes -> função original -> depois
saida = io.StringIO()
with redirect_stdout(saida):
    ola_mundo()
assert saida.getvalue().splitlines() == [
    "Faz algo antes de executar a função.",
    "Olá mundo!",
    "Faz algo depois de executar a função.",
]

# [3] Com @ ou na mão, o resultado é o mesmo
saida_manual = io.StringIO()
with redirect_stdout(saida_manual):
    assert ola_mundo_manual() == "OK"
assert saida_manual.getvalue() == saida.getvalue()

# [2] Argumentos posicionais (args) e nomeados (kwargs) chegam intactos
with redirect_stdout(io.StringIO()):
    assert somar(2, 3) == 5
    assert somar(2.4, 0.4, arredondar=True) == 3


# [2] args é uma TUPLA e kwargs é um DICIONÁRIO
def espiar(*args, **kwargs):
    return args, kwargs


assert espiar(1, 2, cor="azul") == ((1, 2), {"cor": "azul"})

# [3] Depois de decorada, o nome ola_mundo aponta para o envelope
assert ola_mundo.__name__ == "envelope"  # problema resolvido em decorador-wraps-introspeccao.py

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Faz algo antes de executar a função.
Olá mundo!
Faz algo depois de executar a função.
Todos os asserts passaram.
```

### 4.1 Linha do tempo: definição × chamada

O ponto que mais confunde é **quando** cada parte roda. O decorador roda **uma vez**, na definição. O envelope roda **a cada chamada**.

```mermaid
sequenceDiagram
    participant P as Python
    participant D as meu_decorador
    participant E as envelope
    participant F as ola_mundo original

    Note over P,D: Na DEFINIÇÃO (linha do @), uma única vez
    P->>D: meu_decorador(ola_mundo)
    D-->>P: devolve envelope
    Note over P: o nome ola_mundo agora aponta para envelope

    Note over P,F: Em CADA CHAMADA de ola_mundo()
    P->>E: envelope()
    E->>E: print("Faz algo antes...")
    E->>F: funcao()
    F-->>E: "OK"
    E->>E: print("Faz algo depois...")
    E-->>P: "OK"
```

| Momento | O que roda | Quantas vezes |
|---|---|---|
| Definição (`@meu_decorador` + `def`) | O corpo de `meu_decorador`: cria e devolve `envelope` | 1 |
| Chamada `ola_mundo()` | O corpo de `envelope`: antes, original, depois | A cada chamada |

### 4.2 Erros comuns ao escrever um decorador

| Erro | Consequência |
|---|---|
| `return envelope()` (com parênteses) | Executa o envelope na definição e guarda o **resultado** no lugar da função |
| Esquecer `return resultado` no envelope | A função decorada passa a retornar `None` |
| Esquecer `return envelope` no decorador | O nome da função vira `None`, e a chamada lança `TypeError: 'NoneType' object is not callable` |
| `def envelope():` sem `*args, **kwargs` | Funciona para `ola_mundo()`, mas quebra com `TypeError` em funções que têm parâmetros |
| Usar `@decorador` antes de definir o decorador | `NameError` |

---

## 5. *args e **kwargs: repassar argumentos

O envelope não sabe quais parâmetros a função original tem, porque o mesmo decorador serve para qualquer função. Por isso ele **recebe tudo** e **repassa tudo**:

| Sintaxe | Na definição (`def envelope(...)`) | Na chamada (`funcao(...)`) |
|---|---|---|
| `*args` | **Empacota** os argumentos posicionais numa **tupla** | **Desempacota** a tupla de volta em argumentos separados |
| `**kwargs` | **Empacota** os argumentos nomeados num **dicionário** | **Desempacota** o dicionário em `chave=valor` |

```python
somar(2.4, 0.4, arredondar=True)
# dentro do envelope: args = (2.4, 0.4)   kwargs = {"arredondar": True}
# funcao(*args, **kwargs) vira: somar(2.4, 0.4, arredondar=True)
```

**Exemplo cotidiano:** uma transportadora entre a loja e o cliente. Ela não abre as caixas: recebe todos os volumes (`*args`) e todas as etiquetas (`**kwargs`) e entrega do jeito que recebeu.

`args` e `kwargs` são só nomes por convenção. Quem faz o trabalho são os `*` e `**`.

---

## 6. Introspecção e functools.wraps

**Introspecção** é a capacidade de um programa examinar, em tempo de execução, o tipo e os atributos de um objeto: nome, documentação, parâmetros e assim por diante. Ferramentas como `type()`, `callable()`, `hasattr()`, `dir()`, `__name__`, `__doc__` e `inspect.signature()` fazem introspecção.

**O problema:** como o decorador troca a função pelo envelope, a introspecção passa a enxergar o envelope. O nome vira `"envelope"`, a *docstring* some e a assinatura vira `(*args, **kwargs)`. Isso atrapalha mensagens de erro, logs, documentação gerada e ferramentas de teste, que mostram o nome da função errada.

**A solução:** `@functools.wraps(funcao)` dentro do decorador copia os metadados da original para o envelope.

Arquivo: [`decorador-wraps-introspeccao.py`](decorador-wraps-introspeccao.py)

```python
# Introspecção e functools.wraps: o decorador não pode apagar a identidade da função.
# Marcadores de tema nos comentários:
#   [1] introspecção: consultar dados da função em tempo de execução
#   [2] problema: sem wraps, a função decorada "vira" envelope
#   [3] solução: @functools.wraps copia nome, docstring e outros dados
import functools
import inspect


# [2] Decorador SEM wraps
def decorador_sem_wraps(funcao):
    def envelope(*args, **kwargs):
        return funcao(*args, **kwargs)

    return envelope


# [3] Decorador COM wraps: a forma recomendada
def decorador_com_wraps(funcao):
    @functools.wraps(funcao)  # [3] copia os metadados de funcao para envelope
    def envelope(*args, **kwargs):
        return funcao(*args, **kwargs)

    return envelope


@decorador_sem_wraps
def calcular_desconto(preco, percentual):
    """Retorna o preço com desconto aplicado."""
    return preco * (1 - percentual / 100)


@decorador_com_wraps
def calcular_frete(peso_kg, distancia_km):
    """Retorna o valor do frete."""
    return 5 + peso_kg * 0.5 + distancia_km * 0.1


# ---------------------------- Uso ----------------------------

# [1] Introspecção: perguntar à função quem ela é
print("Sem wraps:", calcular_desconto.__name__, "|", calcular_desconto.__doc__)
print("Com wraps:", calcular_frete.__name__, "|", calcular_frete.__doc__)
print("Assinatura:", inspect.signature(calcular_frete))

# --------------------------- Testes --------------------------

# O comportamento é o mesmo nos dois casos
assert calcular_desconto(100, 10) == 90
assert calcular_frete(2, 10) == 7

# [2] Sem wraps: nome, docstring e assinatura viram os do envelope
assert calcular_desconto.__name__ == "envelope"
assert calcular_desconto.__doc__ is None
assert str(inspect.signature(calcular_desconto)) == "(*args, **kwargs)"

# [3] Com wraps: a identidade original é preservada
assert calcular_frete.__name__ == "calcular_frete"
assert calcular_frete.__doc__ == "Retorna o valor do frete."
assert str(inspect.signature(calcular_frete)) == "(peso_kg, distancia_km)"

# [3] wraps também guarda a função original em __wrapped__ (útil em testes)
original = calcular_frete.__wrapped__
assert original.__name__ == "calcular_frete" and original is not calcular_frete

# [1] Outros exemplos de introspecção
assert type(calcular_frete).__name__ == "function"
assert callable(calcular_frete)
assert hasattr(calcular_frete, "__doc__")

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Sem wraps: envelope | None
Com wraps: calcular_frete | Retorna o valor do frete.
Assinatura: (peso_kg, distancia_km)
Todos os asserts passaram.
```

| Atributo | Sem `wraps` | Com `wraps` |
|---|---|---|
| `__name__` | `"envelope"` | Nome original |
| `__doc__` | `None` | *Docstring* original |
| `inspect.signature` | `(*args, **kwargs)` | Parâmetros originais |
| `__wrapped__` | Não existe | Aponta para a função original, sem o decorador |

**Recomendação:** todo decorador deve usar `@functools.wraps(funcao)`. Não muda o comportamento e evita esses problemas.

---

## 7. Decorador com os próprios parâmetros

O título "decoradores com parâmetros" é usado para duas coisas diferentes:

| Situação | Exemplo | Como resolver |
|---|---|---|
| A **função decorada** tem parâmetros | `@meu_decorador` em `somar(a, b)` | `*args, **kwargs` no envelope (seção 5) |
| O **próprio decorador** recebe configuração | `@tentar_novamente(vezes=3)` | Uma camada a mais: uma função que recebe a configuração e devolve o decorador |

O segundo caso tem **três camadas**. Os parênteses em `@tentar_novamente(vezes=3)` **executam** a camada 1, que devolve o decorador de sempre:

```python
@tentar_novamente(vezes=3)
def buscar_status(): ...

# equivale a:
decorador = tentar_novamente(vezes=3)   # camada 1 -> devolve camada 2
buscar_status = decorador(buscar_status) # camada 2 -> devolve camada 3 (envelope)
```

Arquivo: [`decorador-com-parametros.py`](decorador-com-parametros.py)

```python
# Decorador que recebe os PRÓPRIOS parâmetros: @tentar_novamente(vezes=3)
# Uso em testes: repetir uma operação instável (ex.: rede) antes de desistir.
# Marcadores de tema nos comentários:
#   [1] camada 1: recebe a configuração e devolve o decorador
#   [2] camada 2: o decorador de sempre (recebe a função)
#   [3] camada 3: o envelope (roda a cada chamada)
import functools


def tentar_novamente(vezes=3, excecao=ConnectionError):  # [1]
    def decorador(funcao):  # [2]
        @functools.wraps(funcao)
        def envelope(*args, **kwargs):  # [3]
            for tentativa in range(1, vezes + 1):
                try:
                    return funcao(*args, **kwargs)
                except excecao:
                    if tentativa == vezes:
                        raise  # última tentativa: deixa o erro original subir
            # nunca chega aqui: ou retornou, ou relançou o erro

        return envelope

    return decorador


# Simula um serviço que falha nas primeiras chamadas
class ServicoInstavel:
    def __init__(self, falhas_antes_de_funcionar):
        self.falhas_restantes = falhas_antes_de_funcionar
        self.chamadas = 0

    def consultar(self):
        self.chamadas += 1
        if self.falhas_restantes > 0:
            self.falhas_restantes -= 1
            raise ConnectionError("serviço indisponível")
        return "200 OK"


# ---------------------------- Uso ----------------------------

servico = ServicoInstavel(falhas_antes_de_funcionar=2)


# [1] Os parênteses em @tentar_novamente(...) EXECUTAM a camada 1,
#     que devolve o decorador; só então o decorador recebe a função
@tentar_novamente(vezes=3)
def buscar_status():
    return servico.consultar()


print(buscar_status(), "após", servico.chamadas, "chamadas")

# --------------------------- Testes --------------------------

# Falhou 2 vezes e funcionou na 3ª
assert servico.chamadas == 3

# Se falhar mais vezes do que o limite, o erro original sobe
servico_ruim = ServicoInstavel(falhas_antes_de_funcionar=5)


@tentar_novamente(vezes=2)
def buscar_ruim():
    return servico_ruim.consultar()


try:
    buscar_ruim()
    raise AssertionError("deveria ter lançado ConnectionError")
except ConnectionError:
    pass
assert servico_ruim.chamadas == 2  # parou no limite

# Exceção diferente da configurada NÃO é repetida
contador = {"chamadas": 0}


@tentar_novamente(vezes=3)
def dividir_por_zero():
    contador["chamadas"] += 1
    return 1 / 0


try:
    dividir_por_zero()
except ZeroDivisionError:
    pass
assert contador["chamadas"] == 1

# [1] O @ com parâmetros é o mesmo que duas chamadas encadeadas
def consultar_ok():
    return "OK"


manual = tentar_novamente(vezes=3)(consultar_ok)
assert manual() == "OK" and manual.__name__ == "consultar_ok"

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
200 OK após 3 chamadas
Todos os asserts passaram.
```

> **Cuidado em testes:** repetir automaticamente pode **esconder** um defeito real. Um teste que só passa na terceira tentativa é um *flaky test*. Repetição faz sentido para dependências externas instáveis (rede, serviço de terceiros), e não para mascarar falhas do próprio sistema.

---

## 8. Correção das anotações da aula

| Anotação original | Situação | Correção |
|---|---|---|
| Saída comentada do primeiro bloco | ✅ Correta | Conferida na execução |
| "decorator é um partner" | ⚠️ Palavra trocada | *Pattern* (padrão de projeto). O nome vem do padrão *Decorator*: acrescentar comportamento a algo sem alterar o original. O decorador do Python segue essa ideia, mas é um recurso da linguagem aplicado a funções e classes, e não exatamente o padrão clássico, que é feito com objetos |
| "simbolo == @" | ✅ Ideia certa | O `@` é o atalho para `funcao = decorador(funcao)` |
| `@meu_decorador` escrito **antes** de `def meu_decorador` | ❌ Erro | Gera `NameError: name 'meu_decorador' is not defined`, porque o decorador precisa existir antes de ser usado (testado). Provavelmente era só o título do tópico, mas em código não pode ficar ali |
| "args - lista de argumentos" | ⚠️ Impreciso | `args` é uma **tupla**, e não uma lista |
| "kwargs - chave e valor" | ✅ Correto | É um **dicionário** de argumentos nomeados |
| "Decoradores com parâmetros" | ⚠️ Ambíguo | O assunto da aula é a **função decorada** com parâmetros (`*args, **kwargs`). Decorador que recebe os **próprios** parâmetros é outro caso (seção 7) |
| "precisa fazer uma passagem desse parâmetro" | ✅ Correto | Termo técnico: *repassar* (receber com `*args, **kwargs` e chamar `funcao(*args, **kwargs)`) |
| "Instropecção: saber seus próprios atributos em tempo de execução" | ✅ Ideia certa, ortografia não | **Introspecção**. Complemento: no tema de decoradores, ela importa porque o decorador "apaga" o nome e a documentação da função, e `functools.wraps` resolve isso |
| "funcionamento", "contéudo", "parametro" | Ortografia | funcionamento, conteúdo, parâmetro |

---

## 9. Decoradores em testes de software

Decoradores aparecem o tempo todo em ferramentas de teste:

| Decorador | Ferramenta | O que faz |
|---|---|---|
| `@pytest.fixture` | pytest | Marca uma função que prepara dados ou recursos para os testes |
| `@pytest.mark.parametrize("entrada,esperado", [...])` | pytest | Roda o mesmo teste com várias massas de dados. É um decorador com os próprios parâmetros (seção 7) |
| `@pytest.mark.skip(reason=...)` | pytest | Pula o teste, com o motivo registrado |
| `@unittest.skip(...)` | unittest | Mesmo papel no `unittest` |
| `@unittest.mock.patch("modulo.funcao")` | unittest.mock | Troca temporariamente uma dependência por um objeto falso (*mock*) |
| Decorador próprio de log ou tempo | — | Registra entradas, saídas e duração sem poluir a função testada |

Exemplo de `parametrize`, para reconhecer o formato:

```python
import pytest

@pytest.mark.parametrize("idade, esperado", [(17, False), (18, True), (19, True)])
def test_e_maior_idade(idade, esperado):
    assert e_maior_idade(idade) is esperado
```

> Este trecho exige o pacote `pytest` (`pip install pytest`) e uma função `e_maior_idade` importada no arquivo. Ele não foi executado neste guia, e serve só para reconhecer o formato.

---

## 10. Comparação com Java

| Tema | Python | Java |
|---|---|---|
| Função como valor | Toda função já é objeto: `executar(mensagem, "teste")` | Interfaces funcionais e lambdas: `Function<String, String> f = n -> "oi " + n;` ou referência de método `this::mensagem` |
| Closure | Função interna lembra variáveis externas | Lambda captura variáveis *effectively final* (que não mudam depois de atribuídas) |
| `@` | **Executa código**: substitui a função pelo envelope | **Annotation**: só metadados (`@Override`, `@Test`). Por si só, não muda o comportamento |
| Acrescentar comportamento antes e depois | Decorador | Proxy, AOP (ex.: Spring `@Transactional`), ou o padrão Decorator com classes |
| Introspecção | `__name__`, `inspect`, `type()` | Reflection: `getClass()`, `getMethods()`, `getAnnotations()` |
| Varargs | `*args` (tupla) e `**kwargs` (dicionário) | `String... args` (array). Não existe equivalente a `**kwargs` |

O `@` parece igual nas duas linguagens, mas o significado é diferente. Em Java, `@Test` é uma etiqueta que o JUnit **lê** por reflection. Em Python, `@decorador` **troca** a função.

---

## 11. Tabela-resumo

| Conceito | Definição curta | Exemplo |
|---|---|---|
| Objeto de primeira classe | Função pode ser guardada, passada e devolvida | `apelido = mensagem` |
| Função de ordem superior (*higher-order function*) | Recebe ou devolve função | `executar(funcao, nome)` |
| Closure | Função interna que lembra variáveis de onde foi criada | `criar_saudacao("Bom dia")` |
| Decorador | Recebe uma função e devolve um envelope que a envolve | `@meu_decorador` |
| `@` | Atalho para `f = decorador(f)` | Roda uma vez, na definição |
| `*args` / `**kwargs` | Empacotam (tupla/dicionário) e repassam argumentos | `funcao(*args, **kwargs)` |
| Introspecção | Examinar o objeto em tempo de execução | `f.__name__`, `inspect.signature(f)` |
| `functools.wraps` | Preserva nome, *docstring* e assinatura da original | `@functools.wraps(funcao)` |
| Decorador com parâmetros próprios | Três camadas: configuração, decorador, envelope | `@tentar_novamente(vezes=3)` |

---

## Fontes

- Glossário oficial do Python, verbete *decorator* (português): <https://docs.python.org/pt-br/3/glossary.html#term-decorator>
- Documentação de `functools.wraps` (português): <https://docs.python.org/pt-br/3/library/functools.html#functools.wraps>
- Documentação do módulo `inspect` (português): <https://docs.python.org/pt-br/3/library/inspect.html>
- Repositório de aulas da DIO, módulo "03 - Decoradores, Iteradores e Geradores" (aulas 4 a 5.1): <https://github.com/digitalinnovationone/trilha-python-dio>