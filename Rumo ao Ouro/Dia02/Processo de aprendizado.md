# Processo de aprendizado: pytest

**Tema atual:** Dia 02, primeiros passos com o pytest.

O texto com `>` na frente é **meu**, sem trocar as palavras. A validação abaixo dele é da IA, com resultados testados no pytest 7.3.1, a versão da prova.

## Sumário

1. [Painel](#1-painel)
2. [Registros](#2-registros)
3. [Perguntas](#3-perguntas)
4. [Explicações aprofundadas](#4-explicações-aprofundadas)
5. [Rascunho](#5-rascunho)

---

## 1. Painel

| # | Assunto | Situação | O que falta |
|---|---|---|---|
| 1 | O que é o pytest | **Certo** | Nada |
| 2 | `assert` | **Corrigir** | `=` e `==` são diferentes: [explicação 4.1](#41-a-diferença-entre--e-) |
| 3 | Nomes | **Certo** | Nada |
| 4 | `pytest.raises` e `match` | **Certo** | Responder à P2 |
| 5 | Comandos | **Certo** | Nada |
| 6 | Leitura de falhas | **Certo** | Responder à P3 |
| 7 | Cuidado com o `input` | **Em aberto** | Responder à P1 |

---

## 2. Registros

### Registro 1. O que é o pytest

**Meu entendimento**

> Pytest é um programa que roda suas conferencias por você
>
> Iria substituir a IA fazendo cada teste manualmente (antigamente seria você)

**Validação: certo**

Ele substitui o trabalho de **repetir** a conferência. Decidir **o que** conferir continua sendo seu: o pytest não sabe qual é a regra certa.

### Registro 2. O `assert`

**Meu entendimento**

> Assert: é incontestavel
>
> assert 2+2 = 4 - qualquer coisa diferente disso. Falha

**Validação: corrigir**

- **Certo:** a ideia. Se não for verdade, falha.
- **Corrigir:** são **dois** sinais de igual, `assert 2 + 2 == 4`. Com um só, o Python nem roda o arquivo. A [explicação 4.1](#41-a-diferença-entre--e-) mostra o motivo.

### Registro 3. Os nomes

**Meu entendimento**

> Nomes:
>
> Arquivo (test_placa.py) = Pytest procura arquivos iniciados em test_ ou finalizados em _test.py
>
> Função (test_placa_vazia)= Dentro deles, só roda funções com test_

**Validação: certo**

**Cuidado:** uma função chamada `placa_vazia_test` é ignorada **sem aviso**. Nas funções, o `test` vem no começo.

### Registro 4. Verificar erro

**Meu entendimento**

> ```python
> import pytest
>
> from placa import validar_placa
>
>
> def test_placa_valida():
>     assert validar_placa("ABC1D23") == "ABC1D23"
>
>
> def test_placa_vazia():
>     with pytest.raises(ValueError, match="Placa vazia"):
>         validar_placa("")
> ```
>
> pytest.raises - Verificação de erro:
>
> O teste passa se o erro acontecer
>
> with pytest.raises(ValueError) -> Espero um valueError aqui dentro
>
> match="Placa vazia" -> "E a mensagem precisa conter isso"
>
> Por que sem a mensagem qualquer ValueError seruvuruam até de regras alheias
>
> Asser validar_placa("") == "Placa vazia" não funciona: A função lanã a mensagem, não a devolve

**Validação: certo**

Você acertou o ponto mais importante: sem a mensagem, o teste pode passar pela regra **errada**.

**Para completar:** o `match` lê o texto como **regex**, uma linguagem de busca em que alguns símbolos têm outro sentido, como `( ) ? . *`. Por isso, use um trecho sem símbolos:

| `match` para `Folder name too long (max 255 characters)` | Resultado |
|---|---|
| `"too long"` | Passa |
| `"too long (max 255 characters)"` | **Falha**, por causa dos parênteses |

### Registro 5. Os comandos

**Meu entendimento**

> Come true:
>
> pytest -v = Roda tudo e mostra o nome de cada teste
>
> pytest -k vazia = Roda só os testes com "vazia" no nome
>
> Setinha verde = Roda só aquele teste

**Validação: certo**

O `-k` também olha o nome do **arquivo**. `pytest -k placa` roda todos os testes de `test_placa.py`.

### Registro 6. Leitura de falhas

**Meu entendimento**

> Leitura de falhas
>
> ```text
> >       assert validar_placa("ABC1D23") == "ABC1D24"
> E       AssertionError: assert 'ABC1D23' == 'ABC1D24'
> ```
>
> `>` = Marca a linha que falhou
>
> E = explicação do erro
>
> Esquerda: o que veio
>
> Direita: o que você esperava
>
> | Mensagem | Significa |
> |---|---|
> | AssertionError | O valor veio diferente |
> | DID NOT RAISE | Você esperava um erro, e ele não aconteceu |
> | Regex pattern did not match | O erro aconteceu, mas com outra mensagem |

**Validação: certo**

Esquerda e direita dependem de **como você escreve**. Mantenha sempre a chamada à esquerda do `==` e o esperado à direita.

### Registro 7. Cuidado com o `input`

**Meu entendimento**

> Cuidado com o input
>
> O seu atividade01.py da placa tem um input solto no fim. O import roda o arquivo inteiro, e o pytest para com erro. Ponha essa parte dentro de:
>
> Por que cuidado com o input
>
> ```python
> if __name__ == "__main__":
>     placa = input("Placa: ")
>     # ... o try/except continua aqui
> ```

**Em aberto**

Este trecho ainda está com as palavras da IA, e a sua linha "Por que cuidado com o input" ficou sem resposta. Responda na P1, do seu jeito.

---

## 3. Perguntas

Responder **sem consultar** e antes de testar.

### P1. Por que cuidado com o `input`?

Explique com as suas palavras: quem roda o `input`, se o teste só queria a função `validar_placa`? O que o `if __name__ == "__main__":` muda?

**Minha resposta**

> 

### P2. Passa ou falha?

```python
def test_placa_com_traco():
    with pytest.raises(ValueError):
        validar_placa("ABC-1234")
```

Eu queria provar a regra do **caractere proibido**. O teste passa? Ele prova o que eu queria? Conte os caracteres antes de responder.

**Minha resposta**

> 

### P3. Qual mensagem aparece?

```python
def test_placa_boa():
    with pytest.raises(ValueError):
        validar_placa("ABC1D23")
```

Qual das três mensagens da tabela do Registro 6 aparece, e por quê?

**Minha resposta**

> 

---

## 4. Explicações aprofundadas

### 4.1 A diferença entre `=` e `==`

São dois trabalhos diferentes, com sinais parecidos:

| Sinal | Nome | Significa | Exemplo |
|---|---|---|---|
| `=` | Atribuição | **Guarde** este valor neste nome | `placa = "ABC1D23"` |
| `==` | Comparação | Isto é **igual** àquilo? | `placa == "ABC1D23"` |

O `=` é uma **ordem**. O `==` é uma **pergunta**, e toda pergunta de comparação responde `True` ou `False`.

#### Por que o `assert` precisa da pergunta

```python
assert 2 + 2 == 4
```

1. O Python calcula `2 + 2` e chega a `4`.
2. Pergunta: `4 == 4`? A resposta é `True`.
3. O `assert` recebe `True` e deixa seguir. Se recebesse `False`, lançaria `AssertionError`.

Com um sinal só, não há pergunta, e o `assert` não tem o que avaliar:

```text
    assert 2+2 = 4
               ^
SyntaxError: invalid syntax
```

Em português: "não entendi o que está escrito". O `^` aponta para o lugar do problema: o sinal de igual.

#### `SyntaxError` não é um teste que falhou

| | `AssertionError` | `SyntaxError` |
|---|---|---|
| O que aconteceu | O teste rodou, e o valor veio diferente | O Python não entendeu o texto |
| Os outros testes do arquivo | Rodam normalmente | **Nenhum roda** |
| Onde está o problema | No código testado ou no valor esperado | Na escrita do teste |

É como uma prova: no `AssertionError`, a resposta estava errada. No `SyntaxError`, a folha estava ilegível, e ninguém corrigiu nada.

#### Você já usou os dois

```python
placa = input("Placa: ")      # ordem: guarde
if placa.strip() == "":       # pergunta: é igual?
```

#### Em matemática e física

Em `F = m · a`, o `=` **afirma** que os dois lados são iguais. Em Python, a afirmação não existe: ou você manda guardar, com `=`, ou pergunta, com `==`. Por isso a confusão é tão comum no começo.

**Para lembrar:** um sinal **guarda**, dois sinais **perguntam**.

---

## 5. Rascunho

Escrevo aqui do meu jeito. Quando terminar, aviso a IA.

**O que entendi:**


**O que estou em dúvida:**

