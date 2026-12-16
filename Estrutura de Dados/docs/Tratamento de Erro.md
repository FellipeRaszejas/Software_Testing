# Tratamento de Erros em Python

Este guia explica como o Python lida com erros em tempo de execução: o que é uma exceção e como ler um *traceback*. Ele cobre as estruturas `try`, `except`, `else` e `finally`, como lançar e criar exceções, como encadear erros e quais são os maus hábitos mais comuns. No final, mostra como testar o tratamento de erros com `pytest`.

## Sumário

1. [Erro de sintaxe × exceção](#1-erro-de-sintaxe--exceção)
2. [Lendo um traceback](#2-lendo-um-traceback)
3. [Exceções mais comuns](#3-exceções-mais-comuns)
4. [try e except](#4-try-e-except)
5. [Vários except e a ordem deles](#5-vários-except-e-a-ordem-deles)
6. [Hierarquia de exceções](#6-hierarquia-de-exceções)
7. [Capturando a exceção: as](#7-capturando-a-exceção-as)
8. [else e finally](#8-else-e-finally)
9. [Lançando exceções: raise](#9-lançando-exceções-raise)
10. [Exceções personalizadas](#10-exceções-personalizadas)
11. [Encadeamento: raise ... from](#11-encadeamento-raise--from)
12. [with: limpeza automática](#12-with-limpeza-automática)
13. [EAFP × LBYL](#13-eafp--lbyl)
14. [assert não é tratamento de erro](#14-assert-não-é-tratamento-de-erro)
15. [Recursos recentes: add_note e ExceptionGroup](#15-recursos-recentes-add_note-e-exceptiongroup)
16. [Maus hábitos](#16-maus-hábitos)
17. [Testando exceções com pytest](#17-testando-exceções-com-pytest)
18. [Comparação com Java](#18-comparação-com-java)
19. [Tabela-resumo](#19-tabela-resumo)

> Todos os exemplos foram executados no Python 3.13. Os blocos de Python podem ser rodados na ordem, num terminal (`python`) ou num arquivo `.py`. Os blocos da seção 17 precisam do `pytest` instalado.

---

## 1. Erro de sintaxe × exceção

O Python tem dois momentos em que algo pode dar errado:

| Tipo | Quando acontece | Exemplo | Dá para tratar com `try`? |
|---|---|---|---|
| **Erro de sintaxe** (`SyntaxError`, `IndentationError`) | **Antes** de executar: o Python lê o arquivo inteiro e não entende o código | `if x => 1:` | **Não**: o programa nem começa |
| **Exceção** | **Durante** a execução: o código é válido, mas uma operação falha | `int("abc")`, `1 / 0` | **Sim** |

**Exceção** é um objeto que o Python cria para sinalizar que uma operação não pôde ser concluída. Quando ela acontece, o Python **interrompe** o fluxo normal e procura alguém que a trate. Se ninguém tratar, o programa termina e mostra o *traceback*.

**Exemplo cotidiano:** um caixa eletrônico. Digitar "abc" no valor do saque não deve desligar a máquina inteira. Ela mostra "valor inválido" e volta para a tela inicial. Tratar exceções é exatamente isso: decidir o que o programa faz **quando algo dá errado**, em vez de simplesmente parar.

---

## 2. Lendo um traceback

Arquivo `banco.py`:

```text
1  def converter_valor(texto):
2      return float(texto)
3
4
5  def depositar(saldo, texto):
6      valor = converter_valor(texto)
7      return saldo + valor
8
9
10 depositar(100, "dez reais")
```

Saída ao executar `python banco.py`:

```text
Traceback (most recent call last):
  File "/tmp/tb/banco.py", line 10, in <module>
    depositar(100, "dez reais")
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/tmp/tb/banco.py", line 6, in depositar
    valor = converter_valor(texto)
  File "/tmp/tb/banco.py", line 2, in converter_valor
    return float(texto)
ValueError: could not convert string to float: 'dez reais'
```

| Parte | Significado |
|---|---|
| `Traceback (most recent call last)` | "Rastro" das chamadas. A chamada **mais recente** fica **por último** |
| Cada `File ..., line N, in função` | Um degrau da **pilha de chamadas** (*call stack*): quem chamou quem |
| `~~~~^^^^` | Destaca a parte exata da linha que falhou |
| **Última linha** | **Tipo** da exceção (`ValueError`) e **mensagem** (o que deu errado) |

**Como ler, na prática:**
1. Comece pela **última linha**: ela diz o que aconteceu (`ValueError`: não conseguiu converter "dez reais" em número).
2. Suba até o **último trecho do seu código**: ali está onde aconteceu (`banco.py`, linha 2, em `converter_valor`).
3. Continue subindo para entender **o caminho** até lá: a linha 10 chamou `depositar`, que na linha 6 chamou `converter_valor`.

**Exemplo cotidiano:** o rastreio de uma encomenda, lido de baixo para cima. A última linha é o problema ("entrega não realizada") e as de cima mostram por onde o pacote passou.

---

## 3. Exceções mais comuns

| Exceção | Quando acontece | Exemplo | Mensagem (Python 3.13) |
|---|---|---|---|
| `ValueError` | Tipo certo, **valor** inválido | `int('abc')` | `invalid literal for int() with base 10: 'abc'` |
| `TypeError` | Operação com **tipo** errado | `'a' + 1` | `can only concatenate str (not "int") to str` |
| `ZeroDivisionError` | Divisão por zero | `1 / 0` | `division by zero` |
| `IndexError` | Posição inexistente em sequência | `[1][5]` | `list index out of range` |
| `KeyError` | Chave inexistente em dicionário | `{'a': 1}['b']` | `'b'` |
| `AttributeError` | Atributo ou método inexistente | `None.upper()` | `'NoneType' object has no attribute 'upper'` |
| `NameError` | Nome (variável, função) não definido | `x_inexistente` | `name 'x_inexistente' is not defined` |
| `ModuleNotFoundError` | Módulo não instalado ou nome errado | `import modulo_que_nao_existe` | `No module named 'modulo_que_nao_existe'` |
| `FileNotFoundError` | Arquivo não existe | `open('nao-existe.txt')` | `[Errno 2] No such file or directory: ...` |
| `ValueError` (formato BR) | Número com vírgula | `float('1,5')` | `could not convert string to float: '1,5'` |

**`ValueError` × `TypeError`:** `int("abc")` recebe o **tipo** certo (texto), mas um **valor** que não representa um número, então é `ValueError`. Já `"a" + 1` mistura **tipos** incompatíveis, então é `TypeError`.

---

## 4. try e except

```python
def ler_idade(texto):
    try:
        return int(texto)          # código que PODE falhar
    except ValueError:
        return None                # o que fazer SE falhar com ValueError


assert ler_idade("25") == 25
assert ler_idade("vinte") is None
```

| Bloco | Papel |
|---|---|
| `try` | Contém o código que pode lançar uma exceção |
| `except TipoDeErro` | Executa **só** se ocorrer uma exceção daquele tipo (ou de um subtipo) dentro do `try` |

**Fluxo:**
- Se o `try` termina sem erro, o `except` é **pulado**.
- Se ocorre um erro, o restante do `try` é **abandonado** e o Python procura um `except` compatível.
- Se nenhum `except` combinar, a exceção **continua subindo** para quem chamou a função.

```python
def dividir(a, b):
    try:
        resultado = a / b
        print("esta linha não roda se b for 0")   # abandonada quando há erro
        return resultado
    except ZeroDivisionError:
        return "não é possível dividir por zero"


assert dividir(10, 2) == 5
assert dividir(10, 0) == "não é possível dividir por zero"
```

**Mantenha o `try` pequeno:** coloque dentro dele só a linha que pode falhar. Um `try` com vinte linhas captura erros de linhas que você não pretendia tratar e esconde defeitos.

---

## 5. Vários except e a ordem deles

### 5.1 Um except para cada tipo

```python
def calcular_media(valores, posicao_divisor):
    try:
        divisor = valores[posicao_divisor]
        return sum(valores) / divisor
    except IndexError:
        return "posição inválida"
    except ZeroDivisionError:
        return "divisor zero"
    except TypeError:
        return "a lista tem valores que não são números"


assert calcular_media([10, 2], 1) == 6
assert calcular_media([10, 2], 9) == "posição inválida"
assert calcular_media([10, 0], 1) == "divisor zero"
assert calcular_media([10, "2"], 0) == "a lista tem valores que não são números"
```

### 5.2 Vários tipos no mesmo except

Quando o tratamento é o mesmo, agrupe os tipos numa **tupla**:

```python
def converter(texto):
    try:
        return float(texto)
    except (ValueError, TypeError):
        return 0.0


assert converter("3.5") == 3.5
assert converter("abc") == 0.0     # ValueError
assert converter(None) == 0.0      # TypeError
```

> A partir do **Python 3.14** (PEP 758), os parênteses podem ser omitidos: `except ValueError, TypeError:`. Em versões anteriores, essa forma é `SyntaxError`. Para funcionar em qualquer versão, use parênteses. Este ponto não foi testado aqui (3.13).

### 5.3 A ordem importa: do específico para o genérico

O Python testa os `except` **de cima para baixo** e usa o **primeiro** que combinar. Como um `except` de uma classe pai também captura as classes filhas, o genérico precisa vir **por último**.

```python
def ordem_errada(lista):
    try:
        return lista[10]
    except LookupError:          # pai de IndexError e KeyError: captura primeiro
        return "LookupError genérico"
    except IndexError:           # NUNCA executa
        return "IndexError específico"


assert ordem_errada([1, 2]) == "LookupError genérico"
```

| Ordem | Resultado |
|---|---|
| `except IndexError` → `except LookupError` | ✅ Cada um trata o seu caso |
| `except LookupError` → `except IndexError` | ❌ O segundo nunca executa. **Nem o Python nem o Ruff avisam** (testado com todas as regras do Ruff ativas): só um teste que passe por esse caminho detecta |

---

## 6. Hierarquia de exceções

Exceções são **classes** organizadas por herança. Um `except` de uma classe captura ela e **todas as filhas**.

```text
BaseException
├── KeyboardInterrupt            Ctrl+C
├── SystemExit                   sys.exit()
└── Exception                    ← base de quase tudo que você vai tratar
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    │   └── UnicodeError → UnicodeDecodeError
    ├── TypeError
    ├── AttributeError
    ├── NameError
    ├── ImportError
    │   └── ModuleNotFoundError
    └── OSError (= IOError)
        ├── FileNotFoundError
        ├── PermissionError
        └── ...
```

```python
assert issubclass(ZeroDivisionError, ArithmeticError)
assert issubclass(KeyError, LookupError)
assert issubclass(FileNotFoundError, OSError)
assert not issubclass(KeyboardInterrupt, Exception)   # Ctrl+C NÃO é Exception
assert not issubclass(SystemExit, Exception)
```

| Captura | Pega | Uso |
|---|---|---|
| `except KeyError` | Só `KeyError` | ✅ O normal |
| `except LookupError` | `KeyError` e `IndexError` | Quando o tratamento é igual para os dois |
| `except Exception` | Quase tudo | Só na "borda" do programa, para registrar o erro e não derrubar o sistema (seção 16) |
| `except BaseException` ou `except:` | **Tudo**, inclusive `Ctrl+C` e `sys.exit()` | ❌ Evite: o programa deixa de poder ser interrompido |

**Por que `KeyboardInterrupt` fica fora de `Exception`:** para que um `except Exception` não impeça o usuário de parar o programa com `Ctrl+C`.

---

## 7. Capturando a exceção: as

`except Tipo as nome` guarda o **objeto** da exceção numa variável, para ler a mensagem e os detalhes:

```python
try:
    {"python": 10}["java"]
except KeyError as erro:
    assert type(erro).__name__ == "KeyError"
    assert erro.args == ("java",)        # argumentos com que a exceção foi criada
    assert str(erro) == "'java'"         # mensagem

try:
    open("arquivo-que-nao-existe.txt", encoding="utf-8")
except FileNotFoundError as erro:
    assert erro.errno == 2                               # código do sistema
    assert erro.filename == "arquivo-que-nao-existe.txt"  # qual arquivo
```

| Atributo / função | Conteúdo |
|---|---|
| `str(erro)` | Mensagem legível |
| `repr(erro)` | Tipo + argumentos: `KeyError('java')` |
| `type(erro).__name__` | Nome do tipo: `"KeyError"` |
| `erro.args` | Tupla com os argumentos passados na criação |
| Atributos específicos | `OSError`: `errno`, `filename`, `strerror`. `UnicodeDecodeError`: `reason`, `start` |

**A variável do `as` é apagada ao sair do `except`:**

```python
try:
    1 / 0
except ZeroDivisionError as erro_divisao:
    mensagem = str(erro_divisao)      # para usar depois, copie o que precisa

try:
    erro_divisao
    raise AssertionError("deveria ter lançado NameError")
except NameError:
    pass                              # a variável não existe mais

assert mensagem == "division by zero"
```

O Python apaga essa variável de propósito, para não manter o traceback inteiro preso na memória.

---

## 8. else e finally

```python
def processar(n):
    ordem = []
    try:
        ordem.append("try")
        1 / n
    except ZeroDivisionError:
        ordem.append("except")
    else:
        ordem.append("else")        # só se o try NÃO lançou exceção
    finally:
        ordem.append("finally")     # SEMPRE: com erro, sem erro, com return
    return ordem


assert processar(1) == ["try", "else", "finally"]
assert processar(0) == ["try", "except", "finally"]
```

| Bloco | Executa quando | Uso típico |
|---|---|---|
| `try` | Sempre (até o primeiro erro) | A operação que pode falhar |
| `except` | Ocorreu exceção compatível | Tratar o erro |
| `else` | O `try` terminou **sem** exceção | O que depende do sucesso do `try`, mas **não deve ser protegido** pelo `except` |
| `finally` | **Sempre** | Liberar recursos: fechar arquivo, conexão, registrar o fim |

### 8.1 Por que usar else em vez de colocar tudo no try

```python
def ler_e_dobrar(texto):
    try:
        numero = int(texto)          # só a conversão está protegida
    except ValueError:
        return "entrada inválida"
    else:
        return numero * 2            # um erro AQUI não seria confundido com "entrada inválida"


assert ler_e_dobrar("21") == 42
assert ler_e_dobrar("x") == "entrada inválida"
```

### 8.2 finally roda até com return

```python
registro = []

def consultar():
    try:
        return "dados"
    finally:
        registro.append("conexão fechada")   # roda ANTES do return entregar o valor


assert consultar() == "dados"
assert registro == ["conexão fechada"]
```

**Exemplo cotidiano:** sair de casa. Dê tudo certo ou não no dia, você **sempre** tranca a porta ao sair (`finally`). Só se o compromisso deu certo você vai comemorar (`else`).

---

## 9. Lançando exceções: raise

`raise` **lança** uma exceção. É assim que o **seu** código avisa que recebeu algo inválido.

```python
def sacar(saldo, valor):
    if valor <= 0:
        raise ValueError(f"valor do saque deve ser positivo: {valor}")
    if valor > saldo:
        raise ValueError(f"saldo insuficiente: saldo {saldo}, saque {valor}")
    return saldo - valor


assert sacar(100, 30) == 70

try:
    sacar(100, 500)
except ValueError as erro:
    assert str(erro) == "saldo insuficiente: saldo 100, saque 500"
```

**Boas mensagens de erro** dizem **o que** está errado **e com qual valor**: "saldo insuficiente: saldo 100, saque 500" é mais útil do que só "erro".

### 9.1 Relançar a mesma exceção: raise sozinho

Dentro de um `except`, `raise` sem argumento **relança** a exceção atual, com o traceback original. Serve para fazer algo (registrar, limpar) e deixar o erro continuar subindo:

```python
log = []

def importar(texto):
    try:
        return int(texto)
    except ValueError:
        log.append(f"falha ao importar {texto!r}")
        raise                                 # relança o MESMO ValueError


try:
    importar("abc")
except ValueError:
    pass

assert log == ["falha ao importar 'abc'"]
```

| Forma | Efeito |
|---|---|
| `raise` | Relança a exceção atual, com o traceback original ✅ |
| `raise erro` (a variável do `as`) | Também relança, mas acrescenta a linha atual ao traceback |
| `raise OutroErro(...)` | Lança uma exceção **nova** (ver seção 11) |

---

## 10. Exceções personalizadas

Para erros de **regra de negócio**, crie classes próprias herdando de `Exception`. Assim, quem chama consegue tratar exatamente aquele caso.

```python
class ErroBancario(Exception):
    """Base para todos os erros do sistema bancário."""


class SaldoInsuficienteError(ErroBancario):
    def __init__(self, saldo, valor):
        self.saldo = saldo
        self.valor = valor
        super().__init__(f"saldo insuficiente: saldo {saldo}, saque {valor}")


class ContaBloqueadaError(ErroBancario):
    pass


class Conta:
    def __init__(self, saldo, bloqueada=False):
        self.saldo = saldo
        self.bloqueada = bloqueada

    def sacar(self, valor):
        if self.bloqueada:
            raise ContaBloqueadaError("conta bloqueada para saques")
        if valor > self.saldo:
            raise SaldoInsuficienteError(self.saldo, valor)
        self.saldo -= valor


conta = Conta(100)
try:
    conta.sacar(250)
except SaldoInsuficienteError as erro:
    assert (erro.saldo, erro.valor) == (100, 250)    # dados estruturados, não só texto
    assert str(erro) == "saldo insuficiente: saldo 100, saque 250"

# A classe base captura todos os erros do domínio
for conta_teste, valor in [(Conta(10), 50), (Conta(500, bloqueada=True), 50)]:
    try:
        conta_teste.sacar(valor)
    except ErroBancario as erro:
        assert isinstance(erro, (SaldoInsuficienteError, ContaBloqueadaError))
```

| Prática | Motivo |
|---|---|
| Herdar de `Exception` (não de `BaseException`) | Para ser capturada por `except Exception` |
| Nome terminando em `Error` | Convenção da PEP 8 |
| Uma classe base do domínio (`ErroBancario`) | Quem chama pode tratar tudo de uma vez ou cada caso separado |
| Guardar os dados como atributos (`erro.saldo`) | O tratamento não precisa "ler" a mensagem de texto |
| Chamar `super().__init__(mensagem)` | Para `str(erro)` mostrar a mensagem |

**Exceção personalizada × `ValueError`:**
- Use `ValueError` para **entrada inválida** genérica, como um texto que não é número.
- Use uma exceção própria para **regras de negócio**, como "saldo insuficiente" ou "conta bloqueada".

---

## 11. Encadeamento: raise ... from

Quando um erro técnico causa um erro de negócio, `raise NovoErro(...) from erro_original` cria um **novo** erro, mais claro para quem chama, **sem perder** a causa original.

```python
class ConfiguracaoInvalidaError(Exception):
    pass


def ler_porta(texto):
    try:
        return int(texto)
    except ValueError as erro:
        raise ConfiguracaoInvalidaError(f"porta inválida no arquivo de configuração: {texto!r}") from erro


try:
    ler_porta("oito mil")
except ConfiguracaoInvalidaError as erro:
    assert isinstance(erro.__cause__, ValueError)    # a causa original fica guardada
```

No traceback, as duas exceções aparecem, ligadas pela frase:

```text
ValueError: invalid literal for int() with base 10: 'oito mil'

The above exception was the direct cause of the following exception:

ConfiguracaoInvalidaError: porta inválida no arquivo de configuração: 'oito mil'
```

| Forma | Traceback mostra | Atributo |
|---|---|---|
| `raise Novo(...) from erro` | "was the **direct cause** of" (causa intencional) | `__cause__` |
| `raise Novo(...)` dentro de um `except` | "**During handling** of the above exception, another exception occurred" (parece um segundo erro acidental) | `__context__` |
| `raise Novo(...) from None` | Só o novo erro (esconde a causa) | `__suppress_context__ = True` |

**Recomendação:** ao trocar uma exceção por outra dentro de um `except`, use sempre `from erro`. Isso deixa claro que a troca foi intencional e preserva a pista para quem for depurar.

---

## 12. with: limpeza automática

O `with` garante a limpeza de um recurso (fechar o arquivo, liberar a conexão), **mesmo quando ocorre exceção**. É um `try/finally` embutido.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "dados.txt"
    caminho.write_text("10\nabc\n", encoding="utf-8")

    try:
        with open(caminho, encoding="utf-8") as arquivo:
            numeros = [int(linha) for linha in arquivo]    # falha na linha "abc"
    except ValueError:
        pass

    assert arquivo.closed        # fechado mesmo com o erro no meio da leitura
```

| Sem `with` | Com `with` |
|---|---|
| `f = open(...)` + `try: ...` + `finally: f.close()` | `with open(...) as f: ...` |
| Fácil esquecer o `finally` | Fechamento garantido |

O guia de manipulação de arquivos detalha o `with` com arquivos.

---

## 13. EAFP × LBYL

Duas formas de lidar com situações que podem falhar:

| Estilo | Significado | Exemplo |
|---|---|---|
| **LBYL** (*Look Before You Leap*, "olhe antes de pular") | **Verificar antes** de agir | `if chave in d: valor = d[chave]` |
| **EAFP** (*Easier to Ask Forgiveness than Permission*, "é mais fácil pedir desculpas do que permissão") | **Tentar** e tratar a exceção | `try: valor = d[chave]` + `except KeyError: ...` |

```python
estoque = {"mouse": 5}

# LBYL
if "teclado" in estoque:
    qtd = estoque["teclado"]
else:
    qtd = 0

# EAFP
try:
    qtd = estoque["teclado"]
except KeyError:
    qtd = 0

# Para este caso específico, o próprio dicionário tem a solução mais simples
assert estoque.get("teclado", 0) == 0
```

| Situação | Preferir |
|---|---|
| A falha é rara | EAFP: o caminho normal fica limpo |
| A falha é comum e barata de verificar | LBYL |
| Arquivos e recursos externos | **EAFP**: entre o `if arquivo.exists()` e o `open()`, outro programa pode apagar o arquivo. O `try` não tem essa brecha, chamada *race condition* |
| Existe um método pronto (`dict.get`, `str.isdigit`) | O método pronto |

EAFP é o estilo mais comum em Python.

---

## 14. assert não é tratamento de erro

```python
def sacar_com_assert(saldo, valor):
    assert valor > 0, "valor deve ser positivo"   # ❌ não use para validar entrada
    return saldo - valor
```

| | `assert` | `raise` |
|---|---|---|
| Uso | **Testes** e verificações internas do desenvolvedor ("isto nunca deveria acontecer") | Validar **entradas** e regras de negócio |
| Pode ser desligado? | **Sim**: `python -O` remove todos os `assert` (testado) | Não |
| Exceção | Sempre `AssertionError` | O tipo adequado (`ValueError`, uma exceção própria) |

Com `python -O`, a validação do exemplo acima **desaparece**, e um saque negativo passa. Nos testes, `assert` é a ferramenta certa. No código da aplicação, a validação deve usar `raise`.

---

## 15. Recursos recentes: add_note e ExceptionGroup

### 15.1 `add_note` (Python 3.11+): acrescentar contexto

```python
try:
    try:
        int("x")
    except ValueError as erro:
        erro.add_note("linha 3 do arquivo dados.csv")   # acrescenta informação
        raise
except ValueError as erro:
    assert erro.__notes__ == ["linha 3 do arquivo dados.csv"]
```

A nota aparece no traceback, logo abaixo da mensagem. É útil para dizer **onde** o erro aconteceu (linha do arquivo, ID do registro) sem trocar a exceção.

### 15.2 `ExceptionGroup` e `except*` (Python 3.11+): vários erros de uma vez

Quando o código valida vários campos e quer relatar **todos** os erros, e não só o primeiro:

```python
def validar_usuario(dados):
    erros = []
    if not isinstance(dados.get("nome"), str):
        erros.append(TypeError("nome deve ser texto"))
    if not 0 <= dados.get("idade", -1) <= 130:
        erros.append(ValueError("idade fora da faixa 0-130"))
    if erros:
        raise ExceptionGroup("dados de usuário inválidos", erros)


capturados = []
try:
    validar_usuario({"nome": 123, "idade": 200})
except* ValueError as grupo:
    capturados += [str(e) for e in grupo.exceptions]
except* TypeError as grupo:
    capturados += [str(e) for e in grupo.exceptions]

assert capturados == ["idade fora da faixa 0-130", "nome deve ser texto"]
```

| | `except` | `except*` |
|---|---|---|
| Captura | Uma exceção | Os **subgrupos** de um `ExceptionGroup` |
| Quantos blocos executam | Só o primeiro que combinar | **Todos** os que tiverem exceções correspondentes |

O `ExceptionGroup` é menos comum no dia a dia. Ele aparece em código assíncrono (`asyncio.TaskGroup`) e em validações que acumulam erros.

---

## 16. Maus hábitos

| Mau hábito | Exemplo | Problema | Melhor |
|---|---|---|---|
| `except` sem tipo | `except:` | Captura **tudo**, até `Ctrl+C` e `sys.exit()` | O tipo específico |
| Engolir o erro | `except Exception: pass` | O defeito some sem deixar rastro e reaparece em outro lugar, mais difícil de achar | Tratar de verdade, ou pelo menos registrar com `logging.exception` |
| `try` gigante | 30 linhas dentro do `try` | Captura erros que você não pretendia tratar | Só a linha que pode falhar. O resto no `else` |
| `except` genérico antes do específico | `except Exception` antes de `except ValueError` | O específico nunca executa | Do específico para o genérico |
| Usar exceção como fluxo normal | `try: lista[i]` para decidir o fim de um laço | Código confuso | `for item in lista` |
| `return` dentro do `finally` | `finally: return x` | **Engole** qualquer exceção do `try`, que desaparece sem aviso (testado). No Python 3.14, gera `SyntaxWarning` (PEP 765) | Nunca retornar no `finally` |
| Mensagem vaga | `raise ValueError("erro")` | Não diz o que nem qual valor | `raise ValueError(f"idade inválida: {idade}")` |
| Trocar exceção sem `from` | `except KeyError: raise MeuErro()` | Parece um segundo erro acidental no traceback | `raise MeuErro(...) from erro` |

```python
def engole():
    try:
        raise ValueError("erro importante")
    finally:
        return "tudo certo?"          # a exceção desaparece


assert engole() == "tudo certo?"      # nenhum erro chegou a quem chamou
```

### 16.1 Onde capturar Exception é aceitável: na borda

**Borda** é o ponto mais externo do programa: o laço principal, o tratador de requisições de uma API, um *job* agendado. Ali, capturar `Exception` para **registrar** e manter o sistema no ar é legítimo:

```python
import logging

logging.basicConfig(level=logging.CRITICAL)   # silencia a saída neste exemplo
logger = logging.getLogger("importador")

def importar_lote(linhas):
    importadas, falhas = 0, 0
    for linha in linhas:
        try:
            int(linha)
            importadas += 1
        except Exception:
            logger.exception("falha ao importar a linha %r", linha)   # registra COM traceback
            falhas += 1
    return importadas, falhas


assert importar_lote(["1", "x", "3"]) == (2, 1)    # uma linha ruim não derruba o lote
```

`logger.exception(...)` registra a mensagem **e o traceback completo**. Ele deve ser chamado dentro de um `except`.

---

## 17. Testando exceções com pytest

Um teste de tratamento de erros verifica duas coisas:
1. que a exceção **certa** é lançada na situação de erro;
2. que **nenhuma** exceção é lançada na situação normal.

### 17.1 `pytest.raises`

```python
import pytest


class SaldoInsuficienteError(Exception):
    pass


def sacar(saldo, valor):
    if valor <= 0:
        raise ValueError(f"valor do saque deve ser positivo: {valor}")
    if valor > saldo:
        raise SaldoInsuficienteError(f"saldo insuficiente: saldo {saldo}, saque {valor}")
    return saldo - valor


def test_sacar_valor_valido_retorna_novo_saldo():
    assert sacar(100, 30) == 70


def test_sacar_acima_do_saldo_lanca_saldo_insuficiente():
    with pytest.raises(SaldoInsuficienteError):
        sacar(100, 500)


def test_sacar_valor_negativo_lanca_value_error_com_mensagem():
    with pytest.raises(ValueError, match="deve ser positivo"):
        sacar(100, -5)


def test_mensagem_inclui_os_valores():
    with pytest.raises(SaldoInsuficienteError) as info:
        sacar(100, 500)
    assert str(info.value) == "saldo insuficiente: saldo 100, saque 500"


@pytest.mark.parametrize("valor", [0, -1, -100])
def test_sacar_valores_nao_positivos(valor):
    with pytest.raises(ValueError):
        sacar(100, valor)
```

| Recurso | O que faz |
|---|---|
| `with pytest.raises(Tipo):` | O teste **passa** se o bloco lançar `Tipo` (ou uma subclasse), e **falha** se não lançar nada ou lançar outro tipo |
| `match="texto"` | Também verifica a mensagem. É uma **expressão regular** procurada na mensagem com `re.search` |
| `as info` + `info.value` | Dá acesso ao objeto da exceção, para verificar atributos e a mensagem exata |
| `@pytest.mark.parametrize` | Roda o mesmo teste com vários valores, sem repetir código |

**Cuidado com `match`:** por ser uma expressão regular, caracteres como `(`, `)`, `.`, `?` e `+` têm significado especial. Para comparar um texto literal com esses caracteres, use `re.escape("texto")`, ou compare com `str(info.value)`.

### 17.2 Teste sem pytest (como nos guias anteriores)

```python
try:
    sacar(100, 500)
    raise AssertionError("deveria ter lançado SaldoInsuficienteError")
except SaldoInsuficienteError:
    pass
```

O `raise AssertionError` dentro do `try` é essencial: sem ele, se `sacar` **não** lançasse a exceção, o teste passaria do mesmo jeito. O `pytest.raises` faz essa verificação automaticamente.

### 17.3 O que testar em cada função com tratamento de erro

| Caso | Exemplo para `sacar` |
|---|---|
| Caminho feliz: **sem** exceção | `sacar(100, 30) == 70` |
| Cada tipo de exceção que a função pode lançar | `SaldoInsuficienteError`, `ValueError` |
| Valores-limite de cada condição | `valor = 0`, `valor = saldo` (permitido), `valor = saldo + 1` |
| Mensagem com os dados certos | `"saldo 100, saque 500"` |
| Estado não alterado após o erro | Depois de um saque recusado, o saldo continua igual |

```python
def test_saque_recusado_nao_altera_saldo():
    saldo_inicial = 100
    with pytest.raises(SaldoInsuficienteError):
        sacar(saldo_inicial, 500)
    assert saldo_inicial == 100


def test_sacar_exatamente_o_saldo_e_permitido():   # valor-limite
    assert sacar(100, 100) == 0
```

---

## 18. Comparação com Java

| Python | Java |
|---|---|
| `try:` / `except Tipo as e:` | `try { } catch (Tipo e) { }` |
| `except (A, B) as e:` | `catch (A \| B e)` (*multi-catch*) |
| `else:` | Não existe |
| `finally:` | `finally { }` |
| `raise ValueError("...")` | `throw new IllegalArgumentException("...");` |
| `raise` (relançar) | `throw e;` |
| `raise Novo(...) from e` | `throw new Novo("...", e);` (causa no construtor) |
| `with recurso as r:` | `try (var r = ...) { }` (*try-with-resources*) |
| `Exception` / `BaseException` | `Exception` / `Throwable` (com `Error` para falhas graves da JVM) |
| Todas as exceções são **não verificadas** | Exceções **verificadas** (*checked*): o compilador obriga a tratar ou declarar com `throws` |
| `ValueError` | `IllegalArgumentException` / `NumberFormatException` |
| `KeyError` / `IndexError` | `NoSuchElementException` / `IndexOutOfBoundsException` |
| `AttributeError` em `None` | `NullPointerException` |
| `pytest.raises(Tipo)` | `assertThrows(Tipo.class, () -> ...)` (JUnit 5) |

A maior diferença está nas **exceções verificadas**. Em Java, um método que pode lançar `IOException` precisa declarar `throws IOException`, e quem chama é **obrigado** a tratar. Em Python, nada obriga: a documentação e os testes são as únicas garantias.

---

## 19. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Exceção | Objeto que interrompe o fluxo quando algo falha | Diferente de `SyntaxError`, que impede o programa de começar |
| Traceback | Rastro das chamadas até o erro | Leia de baixo para cima |
| `try` / `except` | Tentar e tratar | `try` pequeno, só com o que pode falhar |
| Vários `except` | Um por tipo, ou uma tupla `(A, B)` | Do específico para o genérico |
| Hierarquia | `except Pai` captura as filhas | `Exception` não inclui `Ctrl+C` |
| `as` | Acesso ao objeto da exceção | A variável é apagada ao sair do `except` |
| `else` | Roda se **não** houve exceção | Separa o sucesso do que é protegido |
| `finally` | Roda **sempre** | Nunca dê `return` dentro dele |
| `raise` | Lança uma exceção | Mensagem com o que está errado e qual valor |
| `raise` sozinho | Relança a exceção atual | Registrar e deixar subir |
| Exceção própria | `class MeuError(Exception)` | Para regras de negócio. Dados como atributos |
| `raise ... from` | Troca a exceção preservando a causa | `__cause__` |
| `with` | Limpeza garantida | É um `try/finally` embutido |
| EAFP | Tentar e tratar | Estilo preferido em Python |
| `assert` | Só para testes e verificações internas | `python -O` o desliga |
| `add_note` / `ExceptionGroup` | Contexto extra / vários erros (3.11+) | `except*` para grupos |
| Borda do sistema | `except Exception` + `logger.exception` | Único lugar onde o genérico é aceitável |
| Testes | `pytest.raises(Tipo, match=...)` | Testar o erro, a mensagem e o estado após o erro |

---

## Fontes

- Erros e exceções, tutorial oficial (português): <https://docs.python.org/pt-br/3/tutorial/errors.html>
- Exceções embutidas e hierarquia (português): <https://docs.python.org/pt-br/3/library/exceptions.html>
- Instrução `try`, referência da linguagem (português): <https://docs.python.org/pt-br/3/reference/compound_stmts.html#the-try-statement>
- `logging.exception` (português): <https://docs.python.org/pt-br/3/library/logging.html#logging.Logger.exception>
- PEP 654, `ExceptionGroup` e `except*`: <https://peps.python.org/pep-0654/>
- PEP 678, `add_note`: <https://peps.python.org/pep-0678/>
- PEP 758, `except` sem parênteses (3.14): <https://peps.python.org/pep-0758/>
- PEP 765, `return` no `finally` (3.14): <https://peps.python.org/pep-0765/>
- `pytest.raises`: <https://docs.pytest.org/en/stable/how-to/assert.html#assertions-about-expected-exceptions>