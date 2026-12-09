# Interpolação de Strings em Python: `%`, `.format()` e f-strings

Este guia mostra as três formas de inserir valores de variáveis dentro de um texto em Python: o estilo antigo com `%`, o método `.format()` e as f-strings, que são a forma recomendada hoje. Todas são comparadas com o mesmo exemplo.

## Sumário

1. [Interpolação com `%` (estilo antigo)](#1-interpolação-com--estilo-antigo)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Especificadores de formato](#12-especificadores-de-formato)
   - [Erro comum: `$s` no lugar de `%s`](#13-erro-comum-s-no-lugar-de-s)
2. [Interpolação com `.format()`](#2-interpolação-com-format)
   - [Posicional vazio](#21-posicional-vazio)
   - [Posicional por índice](#22-posicional-por-índice)
   - [Nomeado](#23-nomeado)
   - [Desempacotamento de dicionário com `**`](#24-desempacotamento-de-dicionário-com-)
3. [F-strings (recomendada)](#3-f-strings-recomendada)
   - [Expressões dentro das chaves](#31-expressões-dentro-das-chaves)
   - [Uso em testes de software](#32-uso-em-testes-de-software)
4. [Comparação entre os três estilos](#4-comparação-entre-os-três-estilos)
5. [Exemplos práticos de código](#5-exemplos-práticos-de-código)
6. [Resumo](#6-resumo)

## 1. Interpolação com `%` (estilo antigo)

O estilo com `%` veio das primeiras versões do Python e foi inspirado na função `printf` da linguagem C. Hoje é pouco usado em código novo, porque é mais verboso e fica propenso a erros quando há muitos valores.

Você coloca marcadores na string e passa os valores em uma tupla depois do `%`, na mesma ordem em que os marcadores aparecem:

```python
print("Nome: %s, idade: %d" % ("Ana", 28))  # Nome: Ana, idade: 28
```

### 1.1 Exemplo cotidiano

Pense em um formulário impresso com lacunas. Você preenche cada lacuna na ordem em que elas aparecem. Se a ordem dos valores estiver errada, o formulário fica preenchido de forma incorreta, sem nenhum aviso.

### 1.2 Especificadores de formato

Os especificadores são sempre em letras minúsculas:

| Especificador | Tipo | Exemplo |
|---|---|---|
| `%s` | Texto, ou qualquer objeto convertido com `str()` | `"%s" % "Python"` → `Python` |
| `%d` ou `%i` | Número inteiro | `"%d" % 28` → `28` |
| `%f` | Número de ponto flutuante | `"%.2f" % 8.5` → `8.50` |

Não existe `%b` para booleano nos formatos de `%`. Valores booleanos costumam ser formatados com `%s` ou `%d`.

### 1.3 Erro comum: `$s` no lugar de `%s`

Escrever `$s` no lugar de `%s` não gera erro, mas o Python não faz nenhuma substituição, e imprime `$s` literalmente. Em um texto longo, esse erro passa despercebido com facilidade.

## 2. Interpolação com `.format()`

O método `.format()` trouxe mais flexibilidade que o `%`. Ele substitui as chaves `{}` pelos argumentos passados ao método.

### 2.1 Posicional vazio

As chaves vazias são preenchidas na ordem dos argumentos:

```python
"Nome: {}, idade: {}".format("Ana", 28)  # Nome: Ana, idade: 28
```

### 2.2 Posicional por índice

Com índices dentro das chaves, você pode reordenar ou reutilizar os argumentos. A contagem começa em `0`:

```python
"{1} tem {0} anos".format(28, "Ana")  # Ana tem 28 anos
```

### 2.3 Nomeado

Os argumentos recebem nomes, e a ordem deixa de importar. O código fica mais legível:

```python
"Nome: {nome}, idade: {idade}".format(nome="Ana", idade=28)
```

### 2.4 Desempacotamento de dicionário com `**`

Quando os dados estão em um dicionário, o `**` transforma cada chave e valor em um argumento nomeado:

```python
pessoa = {"nome": "Ana", "idade": 28}
"Nome: {nome}, idade: {idade}".format(**pessoa)
```

Se o dicionário `pessoa` não tiver sido criado antes dessa linha, o Python lança `NameError: name 'pessoa' is not defined`.

## 3. F-strings (recomendada)

As f-strings são escritas com `f` ou `F` antes das aspas. São a forma mais limpa, rápida e legível de interpolar valores em Python.

```python
nome = "Ana"
idade = 28
print(f"Nome: {nome}, idade: {idade}")
```

### 3.1 Expressões dentro das chaves

Na f-string, a variável é usada diretamente dentro das chaves, sem repetir uma lista de argumentos no final. As chaves também aceitam expressões e métodos:

```python
linguagem = "Python"
print(f"Próxima idade: {idade + 1}")        # Próxima idade: 29
print(f"Linguagem: {linguagem.upper()}")    # Linguagem: PYTHON
print(f"Valor: {8.5:.2f}")                  # Valor: 8.50
```

Essas expressões não funcionam dentro de um `.format()` comum, porque o `.format()` trata o conteúdo das chaves como nome ou índice, e não como expressão.

### 3.2 Uso em testes de software

As f-strings facilitam montar mensagens de falha e logs claros. Por exemplo, em uma verificação de resultado:

```python
f"Esperado {esperado}, mas obtido {obtido} no caso {nome_caso}"
```

Assim, quando um teste falha, a mensagem já mostra o valor esperado, o valor obtido e o caso em que o problema ocorreu.

## 4. Comparação entre os três estilos

| Estilo | Sintaxe | Vantagem | Desvantagem |
|---|---|---|---|
| `%` | `"%s" % valor` | Compatível com código antigo | Verboso e sujeito a erro com muitos valores |
| `.format()` | `"{}".format(valor)` | Permite reordenar, nomear e desempacotar | Mais longo que a f-string |
| f-string | `f"{valor}"` | Legível, direta e aceita expressões | Exige Python 3.6 ou superior |

## 5. Exemplos práticos de código

O código abaixo mostra as seis formas de interpolação com o mesmo texto. Ele já está corrigido: `$s` foi trocado por `%s`, `ling vuagem` por `linguagem`, e `Pyhton` por `Python`.

```python
nome = "guilherme"
idade = 28
profissao = "Programador"
linguagem = "Python"  # Corrigido de 'Pyhton' para teste

# 1. Interpolação com % (usando %s e %d, e corrigindo $s -> %s)
print(
    "1) [%%] Olá, me chamo %s. Eu tenho %d anos de idade, trabalho com %s e estou matriculado no curso de %s."
    % (nome, idade, profissao, linguagem)
)

# 2. Interpolação com .format() - posicional automático
print(
    "2a) [.format() {}] Olá, me chamo {}. Eu tenho {} anos de idade, trabalho com {} e estou matriculado no curso de {}."
    .format(nome, idade, profissao, linguagem)
)

# 3. Interpolação com .format() - índices posicionais (corrigido 'ling vuagem')
print(
    "2b) [.format() índices] Olá, me chamo {3}. Eu tenho {2} anos de idade, trabalho com {1} e estou matriculado no curso de {0}."
    .format(linguagem, profissao, idade, nome)
)

# 4. Interpolação com .format() - argumentos nomeados
print(
    "2c) [.format() nomeado] Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho como {profissao} e estou matriculado no curso de {linguagem}."
    .format(nome=nome, idade=idade, profissao=profissao, linguagem=linguagem)
)

# 5. Interpolação com .format() - desempacotando dicionário com **pessoa
pessoa = {
    "nome": nome,
    "idade": idade,
    "profissao": profissao,
    "linguagem": linguagem,
}
print(
    "2d) [.format() **dict] Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho como {profissao} e estou matriculado no curso de {linguagem}."
    .format(**pessoa)
)

# 6. Interpolação com f-string (recomendado)
print(
    f"3) [f-string] Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho com {profissao} e estou matriculado no curso de {linguagem}."
)
```

## 6. Resumo

| Recurso | Para que serve | Exemplo |
|---|---|---|
| `%s` | Inserir texto com `%` | `"%s" % "Ana"` |
| `%d` | Inserir inteiro com `%` | `"%d" % 28` |
| `%.2f` | Inserir decimal com duas casas | `"%.2f" % 8.5` |
| `{}` | Inserir na ordem dos argumentos | `"{}".format("Ana")` |
| `{0}` | Inserir pelo índice do argumento | `"{1} {0}".format("a", "b")` |
| `{nome}` | Inserir pelo nome do argumento | `"{nome}".format(nome="Ana")` |
| `**dict` | Desempacotar dicionário no `.format()` | `"{nome}".format(**pessoa)` |
| `f"{valor}"` | Inserir variável ou expressão direto na string | `f"{idade + 1}"` |