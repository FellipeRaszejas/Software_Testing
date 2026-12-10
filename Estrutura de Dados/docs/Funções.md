# Funções em Python versus Java

Este guia explica como o Python define e usa funções, compara essa definição com a de Java e mostra parâmetros, valores padrão, retorno de múltiplos valores, funções como objetos de primeira classe e escopo de variáveis.

## Sumário

1. [Funções em Python versus Java](#1-funções-em-python-versus-java)
2. [Parâmetros, retornos e escopo](#2-parâmetros-retornos-e-escopo)
3. [Parâmetros simples, valor padrão e múltiplos retornos](#3-parâmetros-simples-valor-padrão-e-múltiplos-retornos)
4. [Objetos de primeira classe](#4-objetos-de-primeira-classe)
5. [Escopo local, global e o operador de atribuição](#5-escopo-local-global-e-o-operador-de-atribuição)
   - [Boas práticas em testes](#51-boas-práticas-em-testes)
6. [Código prático](#6-código-prático)
7. [Resumo](#7-resumo)

## 1. Funções em Python versus Java

Em Java, tudo gira em torno de classes e objetos. Para criar uma função (chamada de método), é preciso declarar uma classe, definir modificadores de acesso (`public`, `private`, `static`), informar o tipo de retorno e tipar cada parâmetro:

```java
public static int calcularTotal(int a, int b) {
    return a + b;
}
```

Em Python, funções são blocos independentes criados com `def`. Elas suportam programação procedural, funcional e orientada a objetos, sem exigir classe nem tipagem obrigatória na assinatura.

| Aspecto | Java | Python |
|---|---|---|
| Estrutura mínima | Exige uma `class`, mesmo para utilitários simples com `static` | Pode usar `def` solto no módulo ou dentro de uma classe |
| Tipagem na assinatura | Obrigatória para parâmetros e retorno | Dinâmica e opcional. Type hints, como `a: float`, são apenas anotações |
| Sintaxe de bloco | Chaves `{}` e ponto e vírgula `;` | Indentação obrigatória e dois-pontos `:` |
| Múltiplos retornos | Retorna apenas um valor, que precisa ser um objeto, um array ou uma `List` | Retorna vários valores separados por vírgula, empacotados em uma tupla |
| Parâmetros padrão | Sem valor padrão na sintaxe. Usa sobrecarga (*overload*) | Suporta valor padrão direto, como `def saudar(nome="Raszejas")` |

Em Python, uma função sem `return` explícito devolve `None`.

## 2. Parâmetros, retornos e escopo

Os parâmetros são as variáveis listadas na definição da função. Os argumentos são os valores reais passados na chamada.

## 3. Parâmetros simples, valor padrão e múltiplos retornos

* **Sem parâmetro:** `exibir_mensagem()` executa sempre o mesmo bloco.
* **Com parâmetro:** `exibir_mensagem_parametro(nome)` exige um valor na chamada.
* **Valor padrão:** `def exibir_mensagem_parametro_padrao(nome="Raszejas"):` usa `"Raszejas"` se nada for passado, mas aceita outro valor, como `"Fo4r"`.
* **Retorno múltiplo:** `return antecessor, sucessor` devolve uma tupla `(antecessor, sucessor)`. Você pode desempacotá-la em duas variáveis ou acessá-la por índice.

## 4. Objetos de primeira classe

Em Python, funções são **objetos de primeira classe** (*first-class citizens*). Isso significa que elas podem:

* ser guardadas em variáveis, como `operacao = calcular_total`;
* ser passadas como argumento para outras funções, ou recebidas como retorno;
* entrar em estruturas de dados, como listas de validações ou dicionários de estratégias de teste.

## 5. Escopo local, global e o operador de atribuição

Variáveis criadas dentro de uma função são **locais** a ela. Para alterar uma variável do escopo global dentro da função, use a palavra-chave `global`:

```python
salario = 2000

def salario_bonus(bonus):
    global salario
    salario += bonus
    return salario
```

**Atenção ao operador:** o trecho `salario =+ bonus` não soma. Ele coloca o sinal de positivo em `bonus` e atribui o resultado a `salario`. Com `bonus = 500`, o valor de `salario` vira `500`. Para somar ao valor atual, use `salario += bonus`, que resulta em `2500`.

### 5.1 Boas práticas em testes

Alterar variáveis globais dentro de funções deixa os testes imprevisíveis: um teste altera o estado global e quebra o teste seguinte. Prefira receber os valores por parâmetro e devolver o resultado:

```python
def calcular_salario_com_bonus(salario, bonus):
    return salario + bonus
```

Essa versão não depende de estado externo, e o mesmo resultado sai sempre que os mesmos valores forem passados.

## 6. Código prático

O código abaixo pode ser executado no terminal ou no REPL. Ele cobre funções sem parâmetro, com parâmetro e com valor padrão, retorno múltiplo, função como valor em um dicionário e escopo global.

```python
# 1. Funções sem parâmetro, com parâmetro e com valor padrão
def exibir_mensagem():
    print("Primeira função em Python")


def exibir_mensagem_parametro(nome):
    print(f"Olá {nome}, seja bem-vindo(a) ao curso de Python!")


def exibir_mensagem_parametro_padrao(nome="Raszejas"):
    print(f"Olá {nome}, seja bem-vindo(a) ao curso de Python!")


exibir_mensagem()
exibir_mensagem_parametro("Fellipe")
exibir_mensagem_parametro_padrao()
exibir_mensagem_parametro_padrao("Fo4r")


# 2. Cálculo e retorno de múltiplos valores (tupla)
def calcular_total(a, b):
    return a + b


def retorna_antecessor_e_sucessor(n):
    antecessor = n - 1
    sucessor = n + 1
    return antecessor, sucessor


numero_base = 10
print("\nSoma (10 + 5):", calcular_total(numero_base, 5))

ant, suc = retorna_antecessor_e_sucessor(numero_base)
print(f"Antecessor e sucessor de {numero_base}: ({ant}, {suc})")


# 3. Função como objeto de primeira classe (em variável e em estrutura de dados)
def validar_positivo(valor):
    return valor > 0


def validar_nao_vazio(texto):
    return len(texto.strip()) > 0


regras_validacao = {
    "saldo": validar_positivo,
    "usuario": validar_nao_vazio,
}

print("Regra saldo (100):", regras_validacao["saldo"](100))
print("Regra usuario ('qa'):", regras_validacao["usuario"]("qa"))


# 4. Escopo global: usando += corretamente
salario = 2000


def salario_bonus(bonus):
    global salario
    salario += bonus  # soma ao valor existente (evite '=+ bonus')
    return salario


print("Salário após bônus:", salario_bonus(500))
```

Saída esperada:

```text
Primeira função em Python
Olá Fellipe, seja bem-vindo(a) ao curso de Python!
Olá Raszejas, seja bem-vindo(a) ao curso de Python!
Olá Fo4r, seja bem-vindo(a) ao curso de Python!

Soma (10 + 5): 15
Antecessor e sucessor de 10: (9, 11)
Regra saldo (100): True
Regra usuario ('qa'): True
Salário após bônus: 2500
```

## 7. Resumo

| Conceito | Python | Java |
|---|---|---|
| Definição | `def nome(parametros):` | `public static tipo nome(tipo parametros) { }` |
| Retorno | `return` (pode ser múltiplo, em tupla) | `return` (um valor) |
| Valor padrão | `def f(x=1):` | Não existe na sintaxe |
| Sem `return` | Devolve `None` | Depende do tipo, `void` ou um valor |
| Função como valor | Sim, é objeto de primeira classe | Não diretamente (usa interfaces ou lambdas) |
| Alterar global | `global nome` | Não usa esse recurso |