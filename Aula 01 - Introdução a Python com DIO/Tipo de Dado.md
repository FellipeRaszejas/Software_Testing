# Tipos de Dados em Python

Este guia explica o que é um tipo de dado em Python, como a linguagem decide o tipo das variáveis, a diferença entre objetos mutáveis e imutáveis, e apresenta um exemplo prático de cada tipo embutido.

## Sumário

1. [Guia visual dos tipos embutidos](#1-guia-visual-dos-tipos-embutidos)
2. [O que é um tipo de dado](#2-o-que-é-um-tipo-de-dado)
3. [Tipagem dinâmica e forte](#3-tipagem-dinâmica-e-forte)
   - [Tipagem dinâmica](#31-tipagem-dinâmica)
   - [Tipagem forte](#32-tipagem-forte)
4. [Mutabilidade e imutabilidade](#4-mutabilidade-e-imutabilidade)
   - [Exemplo cotidiano](#41-exemplo-cotidiano)
   - [Quais tipos são mutáveis e quais são imutáveis](#42-quais-tipos-são-mutáveis-e-quais-são-imutáveis)
5. [Exemplos práticos de cada tipo](#5-exemplos-práticos-de-cada-tipo)
   - [Dicas de estudo](#51-dicas-de-estudo)
6. [Resumo](#6-resumo)

## 1. Guia visual dos tipos embutidos

![Guia visual dos tipos de dados embutidos do Python, com texto, numéricos, sequências, dict, sets, booleano e binários, indicando quais são mutáveis e quais são imutáveis](imagens/tipos-de-dados-python-guia-visual.jpeg)

*Visão geral dos tipos embutidos (built-in). A cor de cada bloco indica se o tipo é mutável ou imutável.*

## 2. O que é um tipo de dado

Em Python, tudo é um objeto. Cada objeto tem um endereço de memória, um tipo, atributos e métodos. Quando você cria uma variável, o Python cria um objeto com um valor e um tipo, e a variável passa a apontar para ele.

## 3. Tipagem dinâmica e forte

### 3.1 Tipagem dinâmica

Você não precisa declarar o tipo da variável, como em `int x = 5` de outras linguagens. O Python descobre o tipo em tempo de execução, ao avaliar o valor atribuído.

```python
x = 5        # int
x = "cinco"  # agora x é str
```

### 3.2 Tipagem forte

Python não faz conversões implícitas perigosas. Por exemplo, somar um número com um texto gera um erro, e não um resultado inesperado. Para somar, você precisa converter explicitamente.

```python
5 + "10"          # TypeError: unsupported operand type(s)
5 + int("10")     # 15
```

## 4. Mutabilidade e imutabilidade

Este é o conceito mais importante para quem está começando em Python.

* **Imutável:** depois de criado, o valor do objeto não muda. Se você "altera" a variável, o Python cria um novo objeto em outro endereço de memória.
* **Mutável:** o valor pode ser modificado diretamente, no mesmo endereço de memória.

### 4.1 Exemplo cotidiano

Pense em caixas de mudança. Uma **caixa aberta** (mutável) permite tirar e colocar itens sem trocar a caixa. Uma **caixa lacrada** (imutável) não pode ser alterada: se você quer outro conteúdo, precisa pegar uma caixa nova.

Uma lista é como a caixa aberta: você adiciona itens nela. Uma tupla é como a caixa lacrada: ela guarda os mesmos itens para sempre.

### 4.2 Quais tipos são mutáveis e quais são imutáveis

![Legenda da imagem-resumo: verde indica tipos mutáveis e roxo indica tipos imutáveis, com cada tipo em seu bloco](imagens/tipos-de-dados-python-guia-visual.jpeg)

*Na imagem-resumo, a cor de cada tipo indica a mutabilidade: verde para mutável e roxo para imutável. Os selos de categoria (como "Imutável" em Sequências) não valem para todos os tipos, por isso a tabela abaixo é a referência.*

| Categoria | Tipos | Mutabilidade |
|---|---|---|
| Texto | `str` | Imutável |
| Numéricos | `int`, `float`, `complex` | Imutáveis |
| Booleano | `bool` | Imutável |
| Sequências | `list` | Mutável |
| Sequências | `tuple`, `range` | Imutáveis |
| Mapa | `dict` | Mutável |
| Conjuntos | `set` | Mutável |
| Conjuntos | `frozenset` | Imutável |
| Binários | `bytes` | Imutável |
| Binários | `bytearray`, `memoryview` | Mutáveis |

**Atenção:** a mutabilidade é uma propriedade do tipo, e não da categoria. Por isso, dentro da mesma categoria pode haver um tipo mutável e outro imutável (por exemplo, `list` e `tuple`, ou `set` e `frozenset`).

## 5. Exemplos práticos de cada tipo

O código abaixo reúne os principais tipos embutidos, comentados. Ele pode ser copiado e executado no VS Code, no Jupyter, no Replit ou no terminal.

```python
# =====================================================================
# 1. TEXTO: STR (String)
# Representa cadeias de caracteres. São imutáveis e indexáveis.
# =====================================================================
print("--- 1. TEXTO: STR ---")
nome = "Python do Zero"
multilinha = """Este é um texto
com múltiplas linhas."""

print(f"Valor: '{nome}' | Tipo: {type(nome)}")
# Demonstração de métodos úteis:
print(f"Maiúsculo: {nome.upper()}")
print(f"Contém 'Zero'? {'Zero' in nome}")
# Strings são imutáveis: tentar fazer nome[0] = 'p' gera TypeError!
print(f"Fatiamento (Slicing): {nome[:6]}\n")


# =====================================================================
# 2. NUMÉRICOS: int, float, complex
# int: precisão arbitrária (cresce conforme a memória permitir).
# float: precisão dupla (padrão IEEE 754).
# complex: parte real e parte imaginária (usada em física/engenharia).
# =====================================================================
print("--- 2. NUMÉRICOS ---")
inteiro = 42
ponto_flutuante = 3.14159
complexo = 2 + 3j  # 'j' representa a parte imaginária (√-1)

print(f"Inteiro: {inteiro} | Tipo: {type(inteiro)}")
print(f"Float: {ponto_flutuante} | Tipo: {type(ponto_flutuante)}")
print(f"Complexo: {complexo} | Tipo: {type(complexo)} | Real: {complexo.real}, Imag: {complexo.imag}")
# Curiosidade sobre float:
print(f"Divisão resulta sempre em float: 10 / 2 = {10 / 2}\n")


# =====================================================================
# 3. SEQUÊNCIAS: list, tuple, range
# list: mutável, ordenada, dinâmica.
# tuple: imutável, ordenada, mais rápida e segura para dados fixos.
# range: imutável, gera sequências numéricas sob demanda (consome pouca memória).
# =====================================================================
print("--- 3. SEQUÊNCIAS ---")
lista_compras = ["Python", "Dados", 2026]  # Mutável
tupla_coordenadas = (40.7128, -74.0060)   # Imutável (coordenadas de NY)
sequencia_numeros = range(1, 5)            # Representa: 1, 2, 3, 4

print(f"Lista: {lista_compras} | Tipo: {type(lista_compras)}")
print(f"Tupla: {tupla_coordenadas} | Tipo: {type(tupla_coordenadas)}")
print(f"Range: {sequencia_numeros} -> convertido em lista: {list(sequencia_numeros)}")

# Modificando a lista (mutável):
lista_compras.append("Estudos")
print(f"Lista modificada: {lista_compras}")
# Se tentar tupla_coordenadas[0] = 50, dará erro (Tupla é imutável!)\n"


# =====================================================================
# 4. MAPA: dict (Dicionário)
# Coleção mutável de pares chave:valor. Busca instantânea (tabela hash).
# Chaves devem ser de tipos imutáveis (strings, números, tuplas).
# =====================================================================
print("\n--- 4. MAPA: DICT ---")
usuario = {
    "nome": "Carlos",
    "nivel": "Iniciante",
    "linguagens": ["Python", "SQL"]
}

print(f"Dicionário: {usuario} | Tipo: {type(usuario)}")
print(f"Acessando chave 'nome': {usuario['nome']}")
# Adicionando/Alterando valor:
usuario["estudando"] = True
print(f"Dicionário atualizado: {usuario}\n")


# =====================================================================
# 5. COLEÇÃO / CONJUNTOS: set, frozenset
# set: elementos únicos, não ordenados, mutável (útil para eliminar duplicatas).
# frozenset: versão imutável do set (pode ser usado como chave de dicionário).
# =====================================================================
print("--- 5. COLEÇÕES: SET & FROZENSET ---")
numeros_repetidos = [1, 2, 2, 3, 4, 4, 4, 5]
conjunto = set(numeros_repetidos)  # Remove duplicatas automaticamente
conjunto_imutavel = frozenset([10, 20, 30])

print(f"Set (únicos): {conjunto} | Tipo: {type(conjunto)}")
print(f"Frozenset: {conjunto_imutavel} | Tipo: {type(conjunto_imutavel)}")

# Operações de conjunto úteis (ex: união, intersecção):
outro_conjunto = {4, 5, 6, 7}
print(f"Intersecção entre conjuntos: {conjunto.intersection(outro_conjunto)}\n")


# =====================================================================
# 6. BOOLEANO: bool
# True ou False. É uma subclasse de int (True vale 1, False vale 0).
# =====================================================================
print("--- 6. BOOLEANO ---")
is_python_legal = True
is_dificil = False

print(f"is_python_legal: {is_python_legal} | Tipo: {type(is_python_legal)}")
# Provando que bool herda de int:
print(f"True + True = {True + True} (1 + 1)")
print(f"Expressão (5 > 2): {5 > 2}\n")


# =====================================================================
# 7. BINÁRIOS: bytes, bytearray, memoryview
# Usados para lidar com dados de baixo nível (arquivos, rede, imagens).
# bytes: sequência imutável de bytes (0-255).
# bytearray: sequência mutável de bytes.
# memoryview: permite acessar memória de outro objeto binário sem copiar.
# =====================================================================
print("--- 7. BINÁRIOS ---")
dados_bytes = b"Ola Python"  # Prefixo 'b' cria bytes
dados_mutaveis = bytearray(b"Ola Python")
dados_mutaveis[0] = 79  # 79 é o código ASCII de 'O' em maiúsculo

# memoryview: visualização direta do buffer sem copiar dados na memória
visao_memoria = memoryview(dados_bytes)

print(f"Bytes: {dados_bytes} | Tipo: {type(dados_bytes)}")
print(f"Bytearray modificado: {dados_mutaveis} | Tipo: {type(dados_mutaveis)}")
print(f"Memoryview: {visao_memoria} | Primeiro byte: {visao_memoria[0]} (ASCII de 'O')\n")


# =====================================================================
# BÔNUS: Inspecionando tipos e mutabilidade
# =====================================================================
print("--- BÔNUS: INSPEÇÃO ---")
x = 100
print(f"Tipo de x: {type(x)}")
print(f"x é instância de int? {isinstance(x, int)}")
```

### 5.1 Dicas de estudo

**A função `id()`:** use `id(objeto)` para ver o endereço de memória de um objeto. Ao reatribuir uma variável imutável, o `id` muda, o que mostra que o `int` é imutável.

```python
a = 10
print(id(a))
a = a + 1
print(id(a))  # O ID muda, provando que 'int' é imutável!
```

**Qual tipo usar para sequências:**

* Se você precisa alterar, adicionar ou remover elementos, use `list`.
* Se os dados são fixos e não devem ser alterados (como dias da semana ou coordenadas), use `tuple`, que é mais leve e mais segura.

**Dicionário ou set:** ambos usam chaves `{}` na sintaxe, mas `{}` vazio é sempre um dicionário. Para criar um set vazio, use obrigatoriamente `set()`.

## 6. Resumo

Use a imagem da seção 1 como consulta rápida e a tabela abaixo como referência completa.

| Tipo | Categoria | Mutável? | Use quando |
|---|---|---|---|
| `str` | Texto | Não | Textos e nomes |
| `int`, `float`, `complex` | Numéricos | Não | Números inteiros, decimais e complexos |
| `bool` | Booleano | Não | Condições verdadeiro ou falso |
| `list` | Sequência | Sim | Coleções que mudam ao longo do programa |
| `tuple` | Sequência | Não | Dados fixos, como coordenadas |
| `range` | Sequência | Não | Sequências numéricas em laços |
| `dict` | Mapa | Sim | Dados identificados por chave |
| `set` | Conjunto | Sim | Elementos únicos e operações de conjunto |
| `frozenset` | Conjunto | Não | Conjunto fixo, usado como chave de dicionário |
| `bytes` | Binário | Não | Dados brutos imutáveis |
| `bytearray` | Binário | Sim | Dados brutos que precisam ser alterados |
| `memoryview` | Binário | Sim | Acesso a buffers sem copiar dados |