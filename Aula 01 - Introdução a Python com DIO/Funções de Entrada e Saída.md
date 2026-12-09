# Entrada e Saída de Dados em Python: `input()` e `print()`

Este guia explica como o Python recebe dados do usuário com `input()` e como exibe resultados com `print()`, incluindo os argumentos `sep`, `end` e `flush`, a formatação com f-strings e a validação de entradas em cenários de teste.

## Sumário

1. [Entrada de dados com `input()`](#1-entrada-de-dados-com-input)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Impacto em teste de software](#12-impacto-em-teste-de-software)
   - [Entradas inválidas](#13-entradas-inválidas)
2. [Saída de dados com `print()`](#2-saída-de-dados-com-print)
   - [Argumento `sep`](#21-argumento-sep)
   - [Argumento `end`](#22-argumento-end)
   - [Argumento `flush`](#23-argumento-flush)
   - [Formatação com f-strings](#24-formatação-com-f-strings)
3. [Exemplos práticos de código](#3-exemplos-práticos-de-código)
4. [Resumo](#4-resumo)

## 1. Entrada de dados com `input()`

A função `input(prompt)` pausa a execução do programa, exibe a mensagem opcional `prompt` no terminal e aguarda o usuário digitar algo e pressionar `Enter`.

**Regra de ouro:** `input()` sempre retorna uma `str`, mesmo que o usuário digite `42` ou `3.14`. Para usar o valor como número, é preciso converter explicitamente.

```python
idade = input("Digite sua idade: ")  # idade é str, mesmo com "22"
idade = int(idade)                    # agora é int
```

### 1.1 Exemplo cotidiano

Pense em um balcão de pedidos em que o cliente escreve a quantidade em um papel. O atendente lê o papel, mas o número escrito ainda é um texto. Antes de somar a conta, ele precisa interpretar esse texto como quantidade.

### 1.2 Impacto em teste de software

Se uma função espera `int` ou `float` para calcular médias, somas ou limites, passar o retorno de `input()` sem conversão pode causar dois tipos de erro:

* erro de tipo, quando o código tenta fazer operações que só valem para números;
* concatenação indesejada, quando o código soma dois textos. Por exemplo, `"2" + "2"` resulta em `"22"`, e não em `4`.

| Expressão | Resultado | Motivo |
|---|---|---|
| `"2" + "2"` | `"22"` | Dois textos são concatenados |
| `int("2") + int("2")` | `4` | Os textos são convertidos antes da soma |

### 1.3 Entradas inválidas

O usuário pode digitar qualquer coisa: um texto vazio, letras no lugar de números ou espaços extras. Por isso, a entrada deve ser validada:

* `.strip()` remove espaços no início e no fim do texto;
* a conversão (`int()` ou `float()`) pode gerar `ValueError`, que deve ser tratado com `try` e `except`.

## 2. Saída de dados com `print()`

A função `print(*objetos, sep=' ', end='\n', file=sys.stdout, flush=False)` envia informações para a saída padrão, que é o terminal.

### 2.1 Argumento `sep`

Define o que é impresso entre os valores passados no mesmo `print()`. O padrão é um espaço (`' '`).

```python
print("2026", "12", "09", sep="-")  # 2026-12-09
```

### 2.2 Argumento `end`

Define o que é impresso ao final da linha. O padrão é uma quebra de linha (`'\n'`). Com `end=""`, a próxima saída continua na mesma linha.

```python
print("Executando", end=": ")
print("CT01")  # Executando: CT01
```

### 2.3 Argumento `flush`

Quando `True`, força a liberação imediata do buffer de saída. Isso é útil em logs, barras de progresso e scripts interativos, em que a mensagem precisa aparecer na hora, e não quando o buffer encher.

### 2.4 Formatação com f-strings

Além de interpolar variáveis, as f-strings permitem formatar números. Por exemplo, `:.2f` mostra duas casas decimais.

| Formato | Valor | Resultado |
|---|---|---|
| `{valor}` | `87.4567` | `87.4567` |
| `{valor:.2f}` | `87.4567` | `87.46` |
| `{valor:.1f}` | `8.5` | `8.5` |

## 3. Exemplos práticos de código

O código abaixo pode ser executado para testar entrada, saída e validação. As linhas de `input()` estão comentadas para que o script rode sem travar, e a entrada é simulada.

```python
# =====================================================================
# 1. ENTRADA COM input(): SEMPRE RETORNA STR
# =====================================================================
print("--- 1. TESTANDO input() ---")
# Descomente as linhas abaixo para digitar no terminal:
# nome_usuario = input("Digite seu nome: ").strip()
# idade_texto = input("Digite sua idade: ")

# Simulando entradas para rodar direto sem travar o script:
nome_usuario = "  Ana Silva  ".strip()
idade_texto = "22"

print(f"Nome: '{nome_usuario}' | Tipo: {type(nome_usuario)}")
print(f"idade_texto: '{idade_texto}' | Tipo: {type(idade_texto)}")

# Convertendo para int para operar numericamente:
idade_numero = int(idade_texto)
print(f"Daqui a 5 anos terá: {idade_numero + 5} anos\n")


# =====================================================================
# 2. SAÍDA COM print(): sep, end E F-STRINGS
# =====================================================================
print("--- 2. TESTANDO print() (sep e end) ---")
# Usando 'sep' para formatar data, caminho ou log de teste:
print("2026", "12", "09", sep="-")
print("PASS", "login_valido", "14ms", sep=" | ")

# Usando 'end' para manter tudo na mesma linha:
print("Executando cenários", end=": ")
print("CT01", end=" -> ")
print("CT02", end=" -> ")
print("FIM")

# Formatação numérica com f-string (útil para métricas e valores):
cobertura = 87.4567
print(f"Cobertura de testes: {cobertura:.2f}%\n")


# =====================================================================
# 3. CENÁRIO DE TESTE DE SOFTWARE: VALIDANDO ENTRADA NUMÉRICA
# =====================================================================
print("--- 3. VALIDAÇÃO DE ENTRADA (CAIXA PRETA / EXCEÇÕES) ---")

def ler_nota_valida(entrada_simulada: str) -> float:
    """Converte entrada para float e garante que esteja entre 0 e 10."""
    valor = float(entrada_simulada.strip().replace(",", "."))
    if not (0.0 <= valor <= 10.0):
        raise ValueError("A nota deve estar entre 0 e 10.")
    return valor

casos_de_teste = ["8.5", "7,0", "10", "-1", "15", "abc", "   "]

for caso in casos_de_teste:
    try:
        resultado = ler_nota_valida(caso)
        print(f"[PASSOU] entrada={caso!r} -> nota={resultado:.1f}")
    except ValueError as erro:
        print(f"[FALHOU_COMO_ESPERADO] entrada={caso!r} -> {erro}")
```

Na seção 3, a função `ler_nota_valida` converte a entrada, substitui a vírgula por ponto e rejeita valores fora do intervalo de 0 a 10. Os casos inválidos, como `"abc"` e `"   "`, geram `ValueError`, que é capturado no `except`.

## 4. Resumo

| Recurso | Para que serve | Exemplo |
|---|---|---|
| `input(prompt)` | Recebe texto do usuário | `nome = input("Nome: ")` |
| `.strip()` | Remove espaços nas pontas | `"  Ana ".strip()` |
| `print(sep=...)` | Define o separador entre valores | `print("a", "b", sep="-")` |
| `print(end=...)` | Define o final da linha | `print("a", end="")` |
| `print(flush=True)` | Libera a saída imediatamente | `print("...", flush=True)` |
| `:.2f` em f-string | Duas casas decimais | `f"{valor:.2f}"` |