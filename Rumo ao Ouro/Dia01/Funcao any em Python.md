# Função `any` em Python

Consulta rápida sobre o `any`, a partir da linha que barra caracteres proibidos na API:

```python
if any(char in new_name for char in illegal_chars):
    raise ValueError("File name contains illegal characters")
```

Usado no [Processo de aprendizado](Processo%20de%20aprendizado.md), Registro 3.

## 1. O que ele faz

`any` significa "algum". Ele recebe vários valores e responde a uma pergunta: **algum deles é verdadeiro?**

```python
any([False, False, True])    # True:  achou um
any([False, False, False])   # False: não achou nenhum
any([])                      # False: não há nada para achar
```

A resposta é sempre `True` ou `False`. Ele **não** diz qual foi.

## 2. Lendo a linha da API

```python
any(char in new_name for char in illegal_chars)
```

Leia em três partes, começando pelo fim:

| Parte | Em português |
|---|---|
| `for char in illegal_chars` | Para cada caractere proibido da lista... |
| `char in new_name` | ...ele está dentro do nome? `True` ou `False` |
| `any(...)` | Algum deu `True`? |

Juntando: **"algum caractere proibido aparece no nome?"**

As duas palavras `in` fazem coisas diferentes: no `for`, ela **percorre** a lista. Sozinha, ela **pergunta** se está dentro.

## 3. Passo a passo com `"foto?.png"`

| Vez | `char` | `char in "foto?.png"` | O que o `any` faz |
|---|---|---|---|
| 1 | `/` | `False` | Continua |
| 2 | `*` | `False` | Continua |
| 3 | `\` | `False` | Continua |
| 4 | `:` | `False` | Continua |
| 5 | `?` | **`True`** | **Para** e responde `True` |

Os outros cinco (`"`, `<`, `>`, `|`, `@`) nem são testados. Esse comportamento se chama **short-circuit**: com um `True`, a resposta já está decidida.

Para responder `False`, ele precisa testar **todos**.

## 4. O mesmo código com `for`

```python
encontrou = False

for char in illegal_chars:
    if char in new_name:
        encontrou = True
        break

if encontrou:
    raise ValueError("File name contains illegal characters")
```

| No `for` | No `any` |
|---|---|
| `encontrou = False` | Já começa assim |
| `if char in new_name` | `char in new_name` |
| `encontrou = True` e `break` | Para sozinho no primeiro `True` |

Os dois dão o mesmo resultado. O `any` só é mais curto.

## 5. O que vai dentro dos parênteses

`char in new_name for char in illegal_chars` é uma **generator expression**: ela produz um valor por vez, só quando o `any` pede. É isso que permite parar no meio.

Com colchetes, o resultado é igual, mas a lista inteira é montada antes:

```python
any(char in new_name for char in illegal_chars)     # um por vez, para no primeiro True
any([char in new_name for char in illegal_chars])   # testa todos primeiro
```

## 6. Erros comuns

**Perguntar pela lista inteira:**

```python
any(illegal_chars in new_name)
# TypeError: 'in <string>' requires string as left operand, not list
```

Falta o `for`, para testar um caractere de cada vez.

**Esquecer a pergunta:**

```python
any(char for char in illegal_chars)   # True, seja qual for o nome
```

Um texto não vazio conta como verdadeiro. Sem `in new_name`, nada é comparado.

## 7. `any` e `all`

| Função | Pergunta | Lista vazia |
|---|---|---|
| `any` | **Algum** é verdadeiro? | `False` |
| `all` | **Todos** são verdadeiros? | `True` |

```python
notas = [7, 4, 9]

any(nota < 5 for nota in notas)    # True:  alguém ficou abaixo de 5
all(nota >= 5 for nota in notas)   # False: nem todos passaram
```

## 8. Outros usos

```python
# Estoque: algum produto zerado?
any(quantidade == 0 for quantidade in [12, 0, 7])              # True

# Senha: tem algum número?
any(letra.isdigit() for letra in "senha123")                   # True

# Arquivos: algum é PDF?
any(nome.endswith(".pdf") for nome in ["foto.png", "a.txt"])   # False
```

## 9. Para os testes

Como o `any` para no primeiro, um teste com `"a/b"` só prova que a `/` está na lista. Para provar a lista inteira, é preciso **um caso por caractere**. No pytest, isso é feito com `@pytest.mark.parametrize`:

```python
@pytest.mark.parametrize("char", ["/", "*", "\\", ":", "?", "\"", "<", ">", "|", "@"])
def test_nome_com_caractere_proibido(db, char):
    with pytest.raises(ValueError):
        FileManager.rename_file(db, 1, f"foto{char}.png")
```

Este exemplo supõe uma fixture `db` com o arquivo de id 1 já criado. Sem o arquivo, o teste passaria pelo motivo errado: `File not found` também é um `ValueError`. Conferir a mensagem evita isso: `pytest.raises(ValueError, match="illegal characters")`.

## Fonte

[Documentação oficial do Python: `any`](https://docs.python.org/pt-br/3/library/functions.html#any)
