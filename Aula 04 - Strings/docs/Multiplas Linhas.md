# Strings de Múltiplas Linhas com F-string em Python

Este guia explica como montar textos em várias linhas com aspas triplas e f-strings (`f"""..."""` ou `f'''...'''`). A combinação é útil para menus de terminal, mensagens de log, relatórios e textos estruturados em testes. O guia também mostra o efeito da indentação e como evitar espaços indesejados.

Os exemplos executáveis estão no arquivo [`exemplo_fstring_multilinha.py`](exemplo_fstring_multilinha.py).

## Sumário

1. [Aspas triplas](#1-aspas-triplas)
2. [F-string com múltiplas linhas](#2-f-string-com-múltiplas-linhas)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
3. [Quebras de linha no início e no fim](#3-quebras-de-linha-no-início-e-no-fim)
4. [Indentação dentro de funções e blocos](#4-indentação-dentro-de-funções-e-blocos)
5. [Chaves literais dentro da f-string](#5-chaves-literais-dentro-da-f-string)
6. [Uso em teste de software](#6-uso-em-teste-de-software)
7. [Código de exemplo](#7-código-de-exemplo)
8. [Resumo](#8-resumo)

## 1. Aspas triplas

Aspas triplas (`"""` ou `'''`) permitem escrever uma string em várias linhas. As quebras de linha ficam guardadas como `\n`, exatamente como foram digitadas no código.

```python
texto = """Primeira linha
Segunda linha"""
print(repr(texto))  # 'Primeira linha\nSegunda linha'
```

Se o texto estiver todo em uma única linha física, o resultado também fica em uma linha só, mesmo com aspas triplas:

```python
mensagem = """Olá, estou aprendendo Python"""
```

## 2. F-string com múltiplas linhas

Colocar `f` antes das aspas triplas ativa a interpolação. Qualquer `{}` dentro do bloco, em qualquer linha, é substituído pelo valor da expressão.

```python
nome = "fellipe"
print(f"""Olá, {nome}!
Escolha uma opção:
1 - Depositar
2 - Sacar
0 - Sair""")
```

### 2.1 Exemplo cotidiano

Pense em um cartaz de caixa eletrônico impresso com as opções na ordem em que aparecem. O cartaz tem um espaço para o nome do cliente, que é preenchido na hora. O bloco de aspas triplas funciona como esse cartaz: a estrutura fica fixa, e só as lacunas mudam.

## 3. Quebras de linha no início e no fim

No menu do exemplo original, há uma quebra de linha logo depois da abertura `"""` e outra logo antes do fechamento. Por isso:

* a primeira linha do texto é vazia, porque o `\n` inicial faz o texto começar em uma linha nova;
* a última linha impressa também é vazia, porque a string termina com `\n`, e o `print()` acrescenta outra quebra.

Se você não quer essas linhas em branco, escreva a abertura e o fechamento junto ao texto, ou use `.strip()` para remover as quebras das extremidades.

## 4. Indentação dentro de funções e blocos

Esse é o ponto que mais causa problemas. Dentro de uma função, o texto das linhas internas do bloco mantém a indentação do código. Esses espaços entram na string.

```python
def mostrar_menu():
    texto = f"""
    Olá, {nome}!
    1 - Depositar
    """
    return texto
```

O resultado inclui os quatro espaços de cada linha. Para remover esses espaços sem alterar o texto, use `textwrap.dedent()`, que retira o recuo comum a todas as linhas:

```python
import textwrap

def mostrar_menu():
    texto = f"""
    Olá, {nome}!
    1 - Depositar
    """
    return textwrap.dedent(texto)
```

Outra alternativa é montar o texto com quebras explícitas (`\n`), o que deixa a saída mais previsível, mas o código fica menos legível para textos longos.

## 5. Chaves literais dentro da f-string

Como as chaves `{}` são usadas para interpolação, para imprimir uma chave literal dentro de uma f-string é preciso duplicá-la: `{{` vira `{` e `}}` vira `}`.

```python
print(f"""Campo: {{nome}} | valor: {nome}""")
# Campo: {nome} | valor: fellipe
```

Esse recurso é útil quando o texto gerado precisa conter chaves, como em um JSON ou em um modelo de template.

## 6. Uso em teste de software

* **Menus de linha de comando e simuladores:** como no caixa eletrônico, o bloco de texto mantém a interface legível e fácil de revisar.
* **Textos estruturados:** blocos de SQL, JSON ou sumários de execução com ID do caso de teste, status, tempo de resposta e mensagem de erro. Assim, não é preciso concatenar muitas strings com `+` e `\n`.
* **Comparação exata em asserções:** quando um teste compara uma saída de várias linhas com um texto esperado usando `==`, um único espaço ou `\n` a mais ou a menos faz a comparação falhar. Por isso, vale inspecionar o texto exato gerado, com `repr()`, antes de confiar no resultado.

## 7. Código de exemplo

O código abaixo é o exemplo do material original, sem alterações.

```python
nome = "fellipe"

# F-string com múltiplas linhas
mensagem = f"""Olá meu nome é {nome}, estou aprendendo Python"""

print(mensagem)

# Menu com múltiplas linhas
print(f"""
============================MENU=======================

Olá, {nome}! Escolha uma opção:

1 - Depositar
2 - Sacar
0 - Sair

========================================================
""")
```

O arquivo [`exemplo_fstring_multilinha.py`](exemplo_fstring_multilinha.py) reúne esse exemplo com as demonstrações das seções 3, 4, 5 e 6.

## 8. Resumo

| Recurso | Efeito | Exemplo |
|---|---|---|
| `"""..."""` | Texto em várias linhas, com `\n` preservados | `"""linha 1\nlinha 2"""` |
| `f"""..."""` | Interpolação de variáveis em todas as linhas | `f"""Olá, {nome}"""` |
| Quebra no início ou no fim | Cria linhas em branco no resultado | `.strip()` remove |
| Indentação no bloco | Os espaços entram na string | `textwrap.dedent()` remove |
| `{{` e `}}` | Imprimem chaves literais | `f"{{nome}}"` → `{nome}` |