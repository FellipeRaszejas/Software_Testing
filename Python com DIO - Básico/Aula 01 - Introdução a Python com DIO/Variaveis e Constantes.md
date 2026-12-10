# Variáveis e Constantes em Python

Este guia explica como o Python trata variáveis e reatribuição, por que constantes são uma convenção e não um bloqueio técnico, e como nomear variáveis seguindo a PEP 8, o guia de estilo oficial da linguagem.

## Sumário

1. [Variáveis e reatribuição](#1-variáveis-e-reatribuição)
   - [Interpolação com f-strings](#11-interpolação-com-f-strings)
   - [Como funciona por baixo dos panos](#12-como-funciona-por-baixo-dos-panos)
2. [Constantes: convenção versus bloqueio técnico](#2-constantes-convenção-versus-bloqueio-técnico)
3. [Boas práticas de nomenclatura (PEP 8)](#3-boas-práticas-de-nomenclatura-pep-8)
   - [Nomes que não podem ser usados](#31-nomes-que-não-podem-ser-usados)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. Variáveis e reatribuição

Uma variável guarda uma referência a um valor. Ela é criada com um nome e um sinal de igual, e pode receber outro valor depois, o que se chama **reatribuição**.

```python
idade = 23
idade = 24  # reatribuição: a variável passa a apontar para outro valor
```

### 1.1 Interpolação com f-strings

Para mostrar o valor de uma variável dentro de um texto, coloque a letra `f` antes das aspas. Sem o `f`, o Python imprime as chaves literalmente.

| Escrita | Resultado |
|---|---|
| `print("meu nome é {name}")` | `meu nome é {name}` (sem substituição) |
| `print(f"meu nome é {name}")` | `meu nome é guilherme` (com o valor da variável) |

### 1.2 Como funciona por baixo dos panos

Uma variável em Python funciona como uma **etiqueta** colada em um objeto na memória, e não como uma caixa que guarda o valor.

Quando você escreve `age = 23` e depois `age = 24`, o número `23` não é apagado de dentro de uma caixa. A etiqueta `age` é movida para apontar para o objeto `24`. O objeto `23` continua na memória até o Python não ter mais nenhuma etiqueta apontando para ele, e então é descartado.

Pense em uma etiqueta de nome em uma gaveta: você pode mudar a etiqueta de gaveta, mas o conteúdo da gaveta continua sendo o que era.

## 2. Constantes: convenção versus bloqueio técnico

Em Python **não existe** uma palavra-chave `const` nem um bloqueio nativo que impeça a alteração de uma variável escrita em maiúsculo. Se você fizer:

```python
TAXA_APROVACAO = 0.8
TAXA_APROVACAO = 0.5  # o Python aceita essa alteração
```

o código roda normalmente, sem erro.

Então, por que usar maiúsculas? Porque é uma **convenção da comunidade**, definida na PEP 8. Escrever o nome em `UPPER_SNAKE_CASE` avisa você e outros programadores de que o valor é uma configuração fixa, que não deve mudar durante a execução.

Se você quer que um verificador de tipos, como o `mypy`, aponte alterações indevidas, pode usar `typing.Final`. Ela é uma anotação para ferramentas de análise, e não impede a alteração em tempo de execução.

```python
from typing import Final

TAXA_APROVACAO: Final = 0.8
```

## 3. Boas práticas de nomenclatura (PEP 8)

| Estilo | Formato | Uso | Exemplo |
|---|---|---|---|
| `snake_case` | Minúsculas separadas por `_` | Variáveis, funções e módulos | `casos_de_teste_passados` |
| `UPPER_SNAKE_CASE` | Maiúsculas separadas por `_` | Constantes | `MAX_TENTATIVAS` |

**Nomes sugestivos:** evite nomes genéricos, como `x`, `dado1` ou `temp`. Eles são aceitáveis só em contadores simples ou em escopos muito curtos. Em teste de software, nomes como `total_cenarios` ou `tempo_limite_segundos` tornam os testes legíveis e fáceis de manter.

| Ruim | Bom |
|---|---|
| `n = 10` | `total_cenarios = 10` |
| `p = 8` | `cenarios_aprovados = 8` |

### 3.1 Nomes que não podem ser usados

* **Começar com número:** `1_teste` gera erro de sintaxe. Use `teste_1`.
* **Palavras reservadas:** nomes como `if`, `for`, `class`, `True` e `None` são palavras da própria linguagem e não podem ser usados como variáveis.

## 4. Exemplos práticos de código

O código abaixo pode ser copiado e executado para testar os conceitos.

```python
# =====================================================================
# 1. VARIÁVEIS E F-STRINGS (Corrigindo a interpolação com 'f')
# =====================================================================
age = 23
name = "guilherme"

# Errado (imprime literalmente as chaves):
print("Errado -> meu nome é {name} e tenho {age} anos")

# Correto (f-string substitui pelas variáveis):
print(f"Correto -> meu nome é {name} e tenho {age} anos")

# Alterando o valor da variável (reatribuição):
age = 24
print(f"Após aniversário -> meu nome é {name} e tenho {age} anos\n")


# =====================================================================
# 2. CONSTANTES (Convenção em MAIÚSCULO vs. Comportamento do Python)
# =====================================================================
# Convenção: nomes em MAIÚSCULO indicam valores que não devem mudar.
TAXA_MINIMA_APROVACAO = 80.0
NOME_SISTEMA = "SPSkills Tester"

casos_aprovados = 17
total_casos = 20
percentual_aprovacao = (casos_aprovados / total_casos) * 100

aprovado = percentual_aprovacao >= TAXA_MINIMA_APROVACAO
print(f"Sistema: {NOME_SISTEMA}")
print(f"Percentual: {percentual_aprovacao}% | Aprovado? {aprovado}")

# ATENÇÃO: O Python NÃO bloqueia a alteração se você tentar forçar:
# TAXA_MINIMA_APROVACAO = 50.0  # Funciona tecnicamente, mas viola a convenção!


# =====================================================================
# 3. BOAS PRÁTICAS: snake_case e nomes sugestivos
# =====================================================================
# Ruim (pouco descritivo):
# n = 10
# p = 8

# Bom (snake_case e sugestivo para o contexto de testes):
tempo_resposta_ms = 120
limite_sla_ms = 200
dentro_do_sla = tempo_resposta_ms <= limite_sla_ms

print(f"Tempo de resposta: {tempo_resposta_ms}ms | Dentro do SLA? {dentro_do_sla}")
```

## 5. Resumo

| Conceito | O que é | Exemplo |
|---|---|---|
| Variável | Etiqueta que aponta para um objeto | `idade = 23` |
| Reatribuição | Mover a etiqueta para outro objeto | `idade = 24` |
| f-string | Interpolação de variáveis em texto | `f"Idade: {idade}"` |
| Constante por convenção | Nome em maiúsculo que não deve mudar | `TAXA_APROVACAO = 0.8` |
| `Final` | Aviso para verificadores de tipo | `TAXA_APROVACAO: Final = 0.8` |
| `snake_case` | Nome de variável, função e módulo | `total_cenarios` |
| `UPPER_SNAKE_CASE` | Nome de constante | `MAX_TENTATIVAS` |