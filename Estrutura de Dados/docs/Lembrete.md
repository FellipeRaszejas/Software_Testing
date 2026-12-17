# Aprendizado: Onde Colocar o try e o for Dentro de um while

Este documento registra o que aprendi no exercício de remoção de tarefas por índice. A **posição** do `try` e do `for` dentro do `while` muda completamente o comportamento do programa, mesmo usando os mesmos comandos. O documento também traz o código final, a explicação de cada parte e os pontos que ainda merecem atenção.

## Sumário

1. [O exercício](#1-o-exercício)
2. [Lição 1: o try precisa ficar dentro do while](#2-lição-1-o-try-precisa-ficar-dentro-do-while)
3. [Lição 2: o for só exibe, a escolha fica fora dele](#3-lição-2-o-for-só-exibe-a-escolha-fica-fora-dele)
4. [Código final](#4-código-final)
5. [Pontos de atenção que ainda existem](#5-pontos-de-atenção-que-ainda-existem)
6. [Versão com os ajustes](#6-versão-com-os-ajustes)
7. [Resumo](#7-resumo)

> Todos os comportamentos descritos foram comprovados executando o código no Python 3.13 com entradas simuladas.

---

## 1. O exercício

Uma lista `tarefas = ["Estudar Python", "Lavar a louça", "Treinar"]`. Enquanto houver tarefas:
1. exibir a lista numerada;
2. pedir o número da tarefa concluída;
3. removê-la com `.pop()`, tratando `IndexError` (número fora da lista), `ValueError` (letras) e qualquer outro erro com `"ERRO INTERNO INESPERADO: ..."`;
4. exibir a lista atualizada.

O programa termina quando a lista fica vazia.

---

## 2. Lição 1: o try precisa ficar dentro do while

A ordem em que `try` e `while` se encaixam decide **o que acontece depois de um erro**.

```text
try POR FORA do while                    try POR DENTRO do while
───────────────────────                  ────────────────────────
try:                                     while tarefas:
    while tarefas:                           try:
        ... ← erro aqui                          ... ← erro aqui
except ...:                                  except ...:
    ↑                                            ↑
    o erro SAI do while                          o erro é tratado e o programa
    e o programa ACABA                           VOLTA ao while: pede de novo
```

| Posição | Depois de um erro | Resultado |
|---|---|---|
| `try` **fora** do `while` | A exceção interrompe o laço inteiro. O `except` roda **uma vez** e o programa segue para depois do `while` | Uma única letra digitada errado **encerra** o programa |
| `try` **dentro** do `while` | A exceção interrompe só **a volta atual**. O `except` trata, e o `while` começa a próxima volta | Cada tentativa é protegida, e o usuário pode tentar de novo |

**Por quê:** quando uma linha dentro do `try` lança uma exceção, o Python **abandona** tudo o que está dentro do `try`, inclusive um laço inteiro, e pula para o `except`. Se o laço estiver dentro do `try`, ele é abandonado junto.

**Exemplo cotidiano:** uma catraca de ônibus. Se o cartão de **um** passageiro falha, a catraca recusa **aquele** passageiro e continua funcionando para o próximo (`try` dentro). Ela não desliga o ônibus inteiro (`try` fora).

---

## 3. Lição 2: o for só exibe, a escolha fica fora dele

O `for` tem **uma única responsabilidade**: mostrar a lista. O `input` e o `pop` vêm **depois** que o `for` termina.

### 3.1 O erro: escolha dentro do for

```python
while tarefas:
    try:
        for indice, tarefa in enumerate(tarefas, start=1):
            print(f"{indice}.{tarefa}")
            escolha = int(input("Digite: "))           # ← dentro do for
            removida = tarefas.pop(escolha - 1)        # ← dentro do for
            print(f"Removida: {removida} | lista: {tarefas}")
    except IndexError:
        print("indice inválido")
    except ValueError:
        print("valor inválido")
```

Execução real, digitando `1` três vezes:

```text
1.Estudar Python
> Removida: Estudar Python | lista: ['Lavar a louça', 'Treinar']
2.Treinar                                   ← "Lavar a louça" sumiu do menu
> Removida: Lavar a louça | lista: ['Treinar']   ← removeu uma tarefa que nem apareceu
1.Treinar
> Removida: Treinar | lista: []
```

| Problema | Causa |
|---|---|
| Pergunta a cada linha exibida | O `input` está dentro do `for`, então roda uma vez **por tarefa**, antes de a lista inteira aparecer |
| O menu "pula" uma tarefa | O `pop` **altera a lista enquanto o `for` ainda a percorre**. A lista encolhe, os itens mudam de posição e o `for` pula um |
| Remove uma tarefa que o usuário não viu | A numeração mostrada não corresponde mais às posições reais da lista |

**Regra:** **não altere uma lista** (`pop`, `remove`, `append`) **enquanto um `for` a percorre**. O laço perde a referência das posições.

### 3.2 O certo: for termina, depois a escolha

```text
while tarefas:
    try:
        for ...:            ┐
            print(...)      ┘  1. EXIBIR a lista inteira (o for termina aqui)
        escolha = ...          2. PERGUNTAR uma vez
        removida = pop(...)    3. REMOVER uma vez
        print(...)             4. MOSTRAR o resultado
    except ...
```

**Exemplo cotidiano:** um garçom. Primeiro ele entrega o cardápio **inteiro** (o `for`). Depois anota **um** pedido (`input`). Ele não pergunta "vai querer?" a cada prato que lê em voz alta, e não risca pratos do cardápio enquanto o cliente ainda está lendo.

---

## 4. Código final

```python
tarefas = ["Estudar Python", "Lavar a louça", "Treinar"]

while tarefas:
        try:
            #O enumerate entrega pares (número, item). Com start=1, a contagem começa em 1, que é como as pessoas contam:
            for indice, tarefa in enumerate(tarefas, start=1):
                print(f"{indice}.{tarefa}")
                
            escolha = int(input("\nDigite o número da tarefa concluída: "))
                                
            removida = tarefas.pop(escolha - 1)
                
            print(f"\nTarefa concluída: {removida}")
            print(f"Lista atualizada: {tarefas}")
        
        except IndexError:
            print("Esse número não é um indice válido")
        except ValueError:
            print("Esse valor é do tipo str")
        except Exception as erro:
            print(f"ERRO INTERNO INESPERADO: {erro}")
            
print("\nTodas as tarefas foram concluídas!")
```

### 4.1 O que cada parte faz

| Parte | Função |
|---|---|
| `while tarefas:` | Repete enquanto a lista tiver itens. Lista vazia vale como falsa, e o laço para sozinho |
| `try:` dentro do `while` | Protege **cada volta** separadamente (Lição 1) |
| `for ... enumerate(tarefas, start=1)` | **Só exibe** a lista, numerada a partir de 1 (Lição 2) |
| `int(input(...))` | Lê o texto e converte em número. Texto inválido → `ValueError` |
| `tarefas.pop(escolha - 1)` | Converte a numeração do usuário (1, 2, 3) no índice da lista (0, 1, 2). **Remove e devolve** o item. Índice inexistente → `IndexError` |
| Os dois `print` finais do `try` | Só rodam se a conversão e a remoção deram certo |
| Os três `except` | Tratam o erro e devolvem o controle ao `while` |
| `print` final, sem recuo | Fora do `while`: só executa quando a lista esvazia |

### 4.2 Execução real

Entradas: `dois`, `1.5`, `9`, `2`, `1`, `1`.

| Digitou | Resultado | Exceção |
|---|---|---|
| `dois` | Esse valor é do tipo str | `ValueError` |
| `1.5` | Esse valor é do tipo str | `ValueError` (`int` não aceita casas decimais) |
| `9` | Esse número não é um indice válido | `IndexError` (`pop(8)`) |
| `2` | Tarefa concluída: Lavar a louça | — |
| `1` | Tarefa concluída: Estudar Python | — |
| `1` | Tarefa concluída: Treinar → Todas as tarefas foram concluídas! | — |

---

## 5. Pontos de atenção que ainda existem

O código atende ao exercício. Os pontos abaixo foram encontrados testando entradas de borda.

### 5.1 Digitar 0 ou um número negativo remove uma tarefa sem avisar

| Digitou | Vira | Remove |
|---|---|---|
| `0` | `pop(-1)` | **Treinar** (a última) |
| `-1` | `pop(-2)` | **Lavar a louça** (a penúltima) |

Em Python, **índice negativo conta de trás para frente**: `-1` é o último item. Por isso o `pop` não lança `IndexError` e o programa remove uma tarefa que o usuário não escolheu. É um **defeito silencioso**: nenhum erro aparece. Correção: verificar antes do `pop`.

```python
if escolha < 1:
    raise IndexError("o número da tarefa começa em 1")
```

### 5.2 Entrada encerrada gera laço infinito

Se a entrada for encerrada (no Windows, `Ctrl+Z` + Enter), o `input` lança `EOFError`. Ele cai no `except Exception`, o `while` volta e o `input` falha de novo, **para sempre**. No teste, o programa imprimiu mais de 20 MB de "ERRO INTERNO INESPERADO" em 2 segundos. Correção: `break` depois da mensagem do erro inesperado.

### 5.3 A mensagem do ValueError não descreve bem o problema

`"Esse valor é do tipo str"` é imprecisa: o `input` **sempre** devolve `str`, inclusive quando o usuário digita `2`. O `ValueError` significa que **o texto não representa um número inteiro**: `dois` e `1.5` caem aqui. Mensagem mais clara: `"Digite apenas o número inteiro da tarefa."`.

### 5.4 Indentação com 8 espaços

O bloco do `try` está recuado com 8 espaços em relação ao `while`. O Python aceita, porque o recuo é consistente, mas a convenção (PEP 8) é **4 espaços por nível**.

| Ponto | Gravidade | Detectado por |
|---|---|---|
| 0 e negativos removem tarefa | 🐞 Defeito silencioso | Teste de valor-limite (`0`, `-1`) |
| Laço infinito com entrada encerrada | 🐞 Defeito | Teste de entrada inesperada |
| Mensagem do `ValueError` | Clareza | Leitura do código |
| 8 espaços | Estilo | `ruff format` |

---

## 6. Versão com os ajustes

A estrutura do código final se mantém. Mudam só os quatro pontos da seção 5:

```python
tarefas = ["Estudar Python", "Lavar a louça", "Treinar"]

while tarefas:
    try:
        # O enumerate entrega pares (número, item). Com start=1, a contagem começa em 1.
        for indice, tarefa in enumerate(tarefas, start=1):
            print(f"{indice}.{tarefa}")

        escolha = int(input("\nDigite o número da tarefa concluída: "))

        if escolha < 1:  # 0 e negativos virariam índices válidos de trás para frente
            raise IndexError("o número da tarefa começa em 1")

        removida = tarefas.pop(escolha - 1)

        print(f"\nTarefa concluída: {removida}")
        print(f"Lista atualizada: {tarefas}")

    except IndexError:
        print("Esse número não é um índice válido.")
    except ValueError:
        print("Digite apenas o número inteiro da tarefa.")
    except Exception as erro:
        print(f"ERRO INTERNO INESPERADO: {erro}")
        break  # evita repetir o mesmo erro para sempre

print("\nTodas as tarefas foram concluídas!")
```

| Mudança | Motivo |
|---|---|
| `if escolha < 1: raise IndexError(...)` | Bloqueia `0` e negativos (5.1). Lançar o `IndexError` manualmente reaproveita o `except` que já existe |
| `break` no `except Exception` | Encerra em vez de entrar em laço infinito (5.2) |
| Nova mensagem do `ValueError` | Descreve o que o usuário deve fazer (5.3) |
| 4 espaços por nível | Convenção PEP 8 (5.4) |

> O `break` faz o programa sair do `while` com tarefas ainda na lista, e o `print` final mostra "Todas as tarefas foram concluídas!" mesmo assim. Para um exercício, isso é aceitável. Numa aplicação real, a mensagem final deveria verificar `if not tarefas:`.

---

## 7. Resumo

| Aprendizado | Regra |
|---|---|
| Posição do `try` | **Dentro** do `while`: cada tentativa é tratada e o laço continua |
| `try` fora do `while` | Um erro encerra o laço inteiro: o programa acaba na primeira falha |
| Papel do `for` | Só **exibir**. `input` e `pop` vêm **depois** dele |
| Alterar a lista dentro do `for` | Não fazer: as posições mudam e o laço pula itens |
| Ordem dentro do `try` | Exibir → perguntar → converter → remover → mostrar o resultado |
| Quando um erro acontece | As linhas seguintes do `try` não executam, e o controle vai para o `except` |
| Índice negativo | `pop(-1)` é válido (o último item), então `0` e negativos precisam de verificação |
| `except Exception` dentro de laço | Precisa de `break`, ou um erro repetitivo vira laço infinito |