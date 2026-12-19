# Erros e exceções em Python

Guia de consulta rápida do capítulo 8 do tutorial oficial.

> **Versão:** a página oficial é do Python **3.15**. A prova usa o **3.10.0**. A seção 9 lista o que aparece na página e **não funciona** no 3.10. Os exemplos das seções 2 a 8 rodaram no Python 3.10.

## Consulta rápida

| Preciso de | Uso |
|---|---|
| Avisar que algo está errado | `raise ValueError("mensagem")` |
| Reagir a um erro | `try` / `except ValueError as erro` |
| Ler a mensagem | `str(erro)` |
| Rodar algo só se **não** deu erro | `else` |
| Rodar algo **sempre** | `finally` |
| Deixar o erro continuar subindo | `raise` sozinho, dentro do `except` |
| Verificar o erro num teste | `pytest.raises(ValueError, match="...")` |

## 1. Dois tipos de erro

| Tipo | Quando aparece | Exemplo |
|---|---|---|
| **Syntax error** | Antes de rodar: o Python não entende o código | Faltou `:` no `while` |
| **Exception** | Durante a execução: a sintaxe está certa, mas a operação falhou | `10 / 0` |

**Como ler o traceback:** comece pela **última linha**, que traz o tipo e a mensagem. As linhas de cima mostram o caminho até o erro.

| Exception | Causa comum |
|---|---|
| `ValueError` | Tipo certo, valor inválido: `int("abc")` |
| `TypeError` | Tipo errado: `"2" + 2` |
| `NameError` | Nome que não existe |
| `IndexError` | Posição fora da `list` |
| `KeyError` | Chave que não existe no `dict` |
| `FileNotFoundError` | Arquivo não encontrado |
| `ZeroDivisionError` | Divisão por zero |

## 2. `raise`: detectar o erro

`raise` **lança** a exception e interrompe a função na hora. Nada depois dele roda.

```python
def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("Saldo insuficiente")
    return saldo - valor


print(sacar(100, 30))  # 70
```

- `return` devolve um resultado. `raise` lança um erro.
- `as` e `:` **não** pertencem ao `raise`. Eles são do `except`.

## 3. `try` / `except`: reagir ao erro

```python
try:
    idade = int("abc")
    print("Esta linha não roda")
except ValueError as erro:
    print(f"Valor inválido: {erro}")
```

Ordem de execução:

1. O `try` roda linha a linha.
2. Sem erro, o `except` é pulado.
3. Com erro, o **resto do `try` é pulado** e o Python procura um `except` compatível.
4. Se achar, roda esse `except` e segue depois do bloco.
5. Se não achar, o erro sobe para quem chamou. Se ninguém tratar, o programa para.

O `except` também captura erros lançados **dentro das funções** chamadas no `try`. É isso que permite detectar em um arquivo e reagir em outro.

## 4. Vários `except`: a ordem importa

Só o **primeiro** compatível roda. Uma classe captura também as suas subclasses, então vá do específico para o genérico.

```python
def ler_numero(texto):
    try:
        return 100 / int(texto)
    except ValueError:
        return "não é número"
    except ZeroDivisionError:
        return "não pode ser zero"
    except Exception as erro:
        return f"inesperado: {type(erro).__name__}"


print(ler_numero("abc"))  # não é número
print(ler_numero("0"))    # não pode ser zero
print(ler_numero(None))   # inesperado: TypeError
```

Para tratar vários tipos do mesmo jeito, use **parênteses**:

```python
try:
    int("abc")
except (ValueError, TypeError) as erro:
    print(f"Entrada ruim: {erro}")
```

**Hierarquia resumida:**

```text
BaseException
├── KeyboardInterrupt   (Ctrl+C)
├── SystemExit          (sys.exit)
└── Exception
    ├── ValueError
    ├── TypeError
    ├── LookupError     → IndexError, KeyError
    ├── ArithmeticError → ZeroDivisionError
    └── OSError         → FileNotFoundError
```

Evite `except:` sem tipo: ele captura até o `Ctrl+C` e esconde bugs.

## 5. `else` e `finally`

| Bloco | Roda quando |
|---|---|
| `else` | O `try` terminou **sem** erro |
| `finally` | **Sempre**, com ou sem erro |

```python
def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("divisão por zero")
    else:
        print(f"resultado: {resultado}")
    finally:
        print("fim")


dividir(10, 2)  # resultado: 5.0 / fim
dividir(10, 0)  # divisão por zero / fim
```

- Deixe no `try` só a linha que pode falhar. O que depende do sucesso vai no `else`.
- Não use `return` dentro do `finally`: ele substitui o `return` do `try` e pode esconder o erro.

## 6. Relançar e encadear

`raise` sozinho, dentro do `except`, relança o mesmo erro:

```python
def registrar_e_relancar():
    try:
        int("abc")
    except ValueError:
        print("registrando o problema")
        raise


try:
    registrar_e_relancar()
except ValueError as erro:
    print(f"chegou aqui: {erro}")
```

`raise ... from` troca o erro por outro e guarda a causa original:

```python
def carregar_config():
    try:
        open("nao_existe.txt", encoding="utf-8")
    except FileNotFoundError as erro:
        raise RuntimeError("Configuração ausente") from erro


try:
    carregar_config()
except RuntimeError as erro:
    print(erro)                           # Configuração ausente
    print(type(erro.__cause__).__name__)  # FileNotFoundError
```

## 7. Criar a sua exception

Herde de `Exception` e termine o nome com `Error`:

```python
class CotaExcedidaError(Exception):
    """Lançada quando o arquivo não cabe na cota."""


try:
    raise CotaExcedidaError("Espaço insuficiente")
except CotaExcedidaError as erro:
    print(erro)
```

## 8. Arquivos: `with`

O `with` fecha o arquivo mesmo se der erro no meio da leitura:

```python
from pathlib import Path

caminho = Path("exemplo.txt")
caminho.write_text("linha 1\nlinha 2\n", encoding="utf-8")

with caminho.open(encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())

print(arquivo.closed)  # True
```

## 9. Está na página, mas não funciona no Python 3.10

| Recurso | Desde | No 3.10 |
|---|---|---|
| `except ValueError, TypeError:` sem parênteses | 3.14 | `SyntaxError`. Use parênteses |
| `ExceptionGroup` | 3.11 | `NameError` |
| `except*` | 3.11 | `SyntaxError` |
| `erro.add_note("...")` | 3.11 | `AttributeError` |
| Aviso de `return` dentro do `finally` | 3.14 | Nenhum aviso, mas o problema existe |

## 10. Ligação com a prova: `pytest.raises`

```python
import pytest


def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("Saldo insuficiente")
    return saldo - valor


def test_saque_maior_que_saldo():
    with pytest.raises(ValueError, match="insuficiente"):
        sacar(100, 500)
```

- O teste **passa** se o `ValueError` for lançado, e **falha** se nada for lançado.
- `match` procura o texto **dentro** da mensagem, como regex. Caracteres como `(`, `.` e `?` têm significado especial: para texto literal, use `re.escape("...")`.

## Erros comuns

| Código | Problema | Certo |
|---|---|---|
| `raise Exception as erro:` | Mistura `raise` com `except` | `raise ValueError("mensagem")` |
| `print(...)` depois do `raise` | Nunca roda | Colocar antes, ou no `except` |
| `except Exception` em primeiro lugar | Os específicos abaixo nunca rodam | Do específico para o genérico |
| `except ValueError: pass` | Esconde o erro | Tratar, registrar ou relançar |

## Onde está na documentação

| Seção oficial | Assunto | Neste guia |
|---|---|---|
| 8.1 e 8.2 | Erros de sintaxe e exceções | 1 |
| 8.3 | Tratamento | 3, 4 e 5 |
| 8.4 | Lançar exceções | 2 e 6 |
| 8.5 | Encadeamento | 6 |
| 8.6 | Exceções do usuário | 7 |
| 8.7 e 8.8 | Limpeza, `finally` e `with` | 5 e 8 |
| 8.9 e 8.10 | Grupos e notas (3.11 ou mais) | 9 |

A página do Dia 01 chama a 8.6 de "Levantando exceções", mas esse assunto está na **8.4**.

**Complemento da IA, fora do capítulo 8:** a tabela de causas comuns, as versões do 3.10 na seção 9, a seção 10 e a tabela de erros comuns.

Fonte: [Tutorial do Python, Erros e exceções](https://docs.python.org/pt-br/3/tutorial/errors.html), consultada em 19/12/2026.
