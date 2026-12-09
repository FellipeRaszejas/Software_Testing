# Modo Interativo do Python (REPL)

Este guia explica o modo interativo do Python, chamado tecnicamente de REPL, e como usá-lo para testar funções em tempo real, com as funções `dir()` e `help()` para inspecionar o código.

## Sumário

1. [O que é o modo interativo](#1-o-que-é-o-modo-interativo)
2. [Como o REPL funciona por dentro](#2-como-o-repl-funciona-por-dentro)
3. [Por que ele é útil para teste de software](#3-por-que-ele-é-útil-para-teste-de-software)
4. [Inspeção com `dir()`](#4-inspeção-com-dir)
5. [Documentação com `help()`](#5-documentação-com-help)
6. [Fluxo de trabalho prático](#6-fluxo-de-trabalho-prático)
   - [6.1 Inspecionar o escopo](#61-inspecionar-o-escopo)
   - [6.2 Declarar a função](#62-declarar-a-função)
   - [6.3 Consultar a assinatura](#63-consultar-a-assinatura)
   - [6.4 Testar casos de sucesso e de fronteira](#64-testar-casos-de-sucesso-e-de-fronteira)
7. [Dicas úteis](#7-dicas-úteis)
8. [Como iniciar e sair](#8-como-iniciar-e-sair)
9. [Resumo](#9-resumo)

## 1. O que é o modo interativo

O modo interativo, tecnicamente chamado de **REPL** (*Read-Eval-Print Loop*, ou ciclo de leitura, avaliação e impressão), é uma ferramenta nativa do Python que transforma o terminal em um laboratório de testes em tempo real.

Na execução tradicional de scripts, você escreve um arquivo `.py`, salva e roda tudo de uma vez. No modo interativo, cada instrução é executada na hora, e o estado da memória continua disponível enquanto a sessão estiver aberta.

![Terminal com o Python 3.11 mostrando dir(), a definição da função verificar_status_teste, help() e dois testes que retornam True e False](imagens/modo-interativo-terminal-dir-help.jpeg)

*Uma sessão real do modo interativo: a função é definida, inspecionada com `dir()` e `help()`, e testada com valores diferentes.*

## 2. Como o REPL funciona por dentro

Quando você digita `python` (ou `python3`) sem passar nenhum arquivo, e aparecem os três sinais de maior (`>>>`), você entrou no REPL. Ele opera em um ciclo contínuo de quatro etapas:

| Etapa | O que acontece |
|---|---|
| **Read** (ler) | O interpretador aguarda você digitar uma expressão ou bloco e pressionar Enter |
| **Eval** (avaliar) | Ele compila aquela linha para bytecode e a executa |
| **Print** (imprimir) | Se a expressão retornar um valor diferente de `None`, ele mostra o resultado, sem precisar de `print()` |
| **Loop** (repetir) | Ele devolve o cursor `>>>` e mantém as variáveis, funções e imports na memória para o próximo comando |

Ao escrever um bloco indentado, como `def`, `if` ou `for`, o prompt muda de `>>>` para `...`, indicando que o interpretador está aguardando o fim do bloco.

## 3. Por que ele é útil para teste de software

Em garantia de qualidade (QA) e em competições de teste, tempo e precisão são críticos. O modo interativo oferece três vantagens:

* **Feedback instantâneo:** não é preciso criar arquivos temporários, configurar estruturas de projeto ou rodar suítes pesadas para validar uma lógica isolada.
* **Teste exploratório e de caixa-preta:** você pode importar o módulo ou a classe da aplicação e chamar métodos passando valores de fronteira, como `0`, `None`, strings vazias ou números negativos, para encontrar exceções como `ValueError`, `TypeError` ou `ZeroDivisionError`. Quando você também consulta o código interno, o teste passa a ser de caixa-branca.
* **Inspeção dinâmica:** com `dir()` e `help()`, você investiga objetos desconhecidos ou bibliotecas de terceiros sem sair do terminal.

## 4. Inspeção com `dir()`

A função `dir()` mostra nomes e atributos, e seu comportamento depende de receber ou não um argumento.

| Uso | O que mostra |
|---|---|
| `dir()` | Todos os nomes definidos no escopo atual (variáveis, funções, classes, módulos) |
| `dir(objeto)` | Todos os atributos e métodos do objeto ou do tipo, incluindo os métodos especiais como `__init__` e `__len__` |

```python
>>> texto = "SPSkills"
>>> dir(texto)  # Mostra tudo o que uma string sabe fazer (upper, split, replace, etc.)
```

## 5. Documentação com `help()`

A função `help()` lê diretamente as docstrings (os textos escritos entre `"""` `"""`) e a assinatura da função ou classe. Ela mostra quais argumentos o método recebe, quais são obrigatórios, quais têm valor padrão e o que ele retorna.

```python
>>> help(str.replace)
# Exibe: replace(self, old, new, count=-1, /)
```

Se você digitar `help()` sem argumentos, entra em um sub-prompt (`help>`), em que pode pesquisar tópicos como `keywords`, `symbols` ou nomes de módulos. Para sair, digite `quit`.

## 6. Fluxo de trabalho prático

O exemplo a seguir segue a ordem de uma sessão de teste rápida.

### 6.1 Inspecionar o escopo

Ao iniciar uma sessão, `dir()` sem argumentos lista o que está ativo no escopo atual. É útil para confirmar se um módulo foi importado ou se uma variável já existe.

```python
>>> dir()
['__annotations__', '__builtins__', '__doc__', '__loader__', '__name__', '__package__', '__spec__']
```

### 6.2 Declarar a função

Ao criar uma função ou importar um módulo, ele passa a existir no escopo imediatamente.

```python
>>> def calcular_cobertura(testes_passados, total_testes):
...     """Retorna o percentual de cobertura de testes."""
...     return (testes_passados / total_testes) * 100
...
>>> dir()
[..., 'calcular_cobertura']  # Agora a função existe no escopo local!
```

### 6.3 Consultar a assinatura

Se você esqueceu o nome dos parâmetros, a ordem dos argumentos ou o que a função faz, `help()` mostra a documentação e a assinatura.

```python
>>> help(calcular_cobertura)
Help on function calcular_cobertura in module __main__:

calcular_cobertura(testes_passados, total_testes)
    Retorna o percentual de cobertura de testes.
```

### 6.4 Testar casos de sucesso e de fronteira

Sem criar arquivos nem configurar scripts, você chama a função com diferentes entradas diretamente no prompt.

Caso típico:

```python
>>> calcular_cobertura(18, 20)
90.0
```

Caso de limite, que gera erro:

```python
>>> calcular_cobertura(5, 0)
ZeroDivisionError: division by zero
```

Esse teste mostra um problema que precisa ser tratado no código, porque a função não valida o divisor zero.

## 7. Dicas úteis

* **`dir(objeto)`:** passe qualquer objeto, como `dir(str)` ou `dir(math)`, para ver os métodos disponíveis.
* **`_` (underline):** guarda o resultado do último comando executado.

  ```python
  >>> calcular_cobertura(18, 20)
  90.0
  >>> _ * 2
  180.0
  ```

* **`help(objeto.metodo)`:** vá direto ao método que você precisa, como `help(str.split)`.

## 8. Como iniciar e sair

**Para entrar:** abra o terminal ou prompt de comando e digite `python` (no Windows) ou `python3` (no Linux ou Mac).

**Para rodar um arquivo e continuar no modo interativo:** use a flag `-i`. Ela executa o arquivo e, ao terminar, deixa a sessão aberta com as variáveis e funções dele carregadas na memória.

```bash
python -i arquivo.py
```

**Para sair:** digite `exit()` ou `quit()`, ou use o atalho `Ctrl + Z` seguido de Enter (Windows), ou `Ctrl + D` (Linux ou Mac).

## 9. Resumo

| Recurso | Para que serve | Exemplo |
|---|---|---|
| `>>>` | Prompt de linha única | `2 + 2` |
| `...` | Prompt de bloco indentado | `def f():` |
| `dir()` | Lista nomes do escopo atual | `dir()` |
| `dir(objeto)` | Lista métodos e atributos de um objeto | `dir("texto")` |
| `help(função)` | Mostra assinatura e documentação | `help(str.split)` |
| `_` | Guarda o último resultado | `_ * 2` |
| `python -i arquivo.py` | Roda o arquivo e mantém a sessão aberta | Testar funções depois de rodar |
| `exit()` ou `quit()` | Encerra a sessão | `exit()` |