# A forma de se ler os erros em pytest

## 1° Leia de baixo para cima

Exemplo:

```text
======== 2 failed, 13 deselected in 0.17s ========
```

| Palavra | Significa | Situação |
|---|---|---|
| `passed` | O teste rodou e o `assert` foi verdadeiro | **Positivo** |
| `failed` | O teste rodou e o `assert` deu falso | **Negativo**: o código ou o esperado está errado |
| `error` | O teste nem conseguiu rodar | **Está errado**: problema de escrita, `import` ou preparação |
| `deselected` | Você pediu para pular, com o `-k` | **Neutro**: não rodou de propósito |

Com `failed`, o teste funcionou e achou um problema: ele fez o trabalho dele. Com `error`, o teste não funcionou: o problema está antes de qualquer conferência, como um `SyntaxError` ou um arquivo que não existe.

## 2° Quantos e Quais

Exemplo:

```text
collected 15 items / 13 deselected / 2 selected

test_02_contar_vogais.py::test_com_maiscula FAILED     [ 50%]
test_02_contar_vogais.py::test_sem_vogal FAILED        [100%]
```

- **Collected**: Quantos testes o pytest encontrou. Compare com quantos você escreveu. Deu 15 a conta certa dos oito blocos
- **Uma linha por teste**: `arquivo::teste` e o resultado. O `[50%]` é só progresso

## 3° Failure

Só leia se algo der `failed`, Cada falha tem um bloco com nome do teste no título

```text
    def test_com_maiscula():
>       assert contar_vogais("Abacaxi") == 4
E       AssertionError: assert 1 == 4
E        +  where 1 = contar_vogais('Abacaxi')

test_02_contar_vogais.py:12: AssertionError
```

Leia nesta ordem:

| Ordem | Linha | Pergunta que ela responde |
|---|---|---|
| 1 | `E  assert 1 == 4` | **O que deu errado?** Veio 1, eu esperava 4 |
| 2 | `E  + where 1 = contar_vogais('Abacaxi')` | **De onde veio o 1?** Da função, com essa entrada |
| 3 | `>  assert contar_vogais(...)` | **Qual linha do teste?** |
| 4 | `test_02_contar_vogais.py:12` | **Onde fica?** Arquivo e número da linha |

## Apartir disso, decide-se: Quem está errado?

- **A função?**: O valor veio é impossivel para uma função certa. 1 vogal em Abacaxi é impossivel: o erro está na função
- **O teste?**: O esperado é que está errado. Foi o caso do bloco 07, com a frase de 5 palavras e o esperado 4
