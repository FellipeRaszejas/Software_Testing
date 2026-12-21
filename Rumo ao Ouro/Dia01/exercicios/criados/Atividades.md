# Atividades: o modelo em camadas

Cinco atividades para **escrever** o que você leu hoje na API MockCloudDrive, em outras áreas. O modelo é sempre o mesmo:

```text
entrada -> barreiras -> regra -> gravação -> saída
                \-> raise -> sobe -> except -> resposta de erro
```

## Como funciona

| Nível | O que é |
|---|---|
| **Base** | O que hoje já pede. Deve ficar fácil |
| **+1** | Um passo além |
| **+2** | Dois ou três passos além do pedido |

1. Siga a ordem. Cada atividade usa a anterior.
2. Escreva **sem olhar** o código da API. Travou por 15 minutos? Olhe, feche e escreva de novo.
3. Antes de rodar, anote o que espera que apareça.
4. Termine a Base das cinco antes dos +2, se preferir. O +1 não é opcional.
5. O gabarito não está aqui. Os resultados esperados foram testados, então compare com eles.

| # | Atividade | Área | O que treina | O que avança | Arquivo |
|---|---|---|---|---|---|
| 1 | Cancela do estacionamento | Trânsito | `raise`, `any`, ordem das barreiras | Juntar todos os erros, class de erro própria | `atividade01.py` |
| 2 | Termômetros | Física | Traceback, `try` no lugar certo | `else`, `finally`, `raise ... from` | `atividade02.py` |
| 3 | Biblioteca de músicas | Arquivos | `rsplit`, nome repetido | `while`, `set`, caso-limite | `atividade03.py` |
| 4 | Reservas de hotel | Banco de dados | `commit`, busca filtrada | `rollback`, SQL injection | `atividade04.py` |
| 5 | API da livraria | Web e testes | Todas as camadas | 409, `pytest`, fixture, `parametrize` | pasta `atividade05` |

---

## Atividade 1. Cancela do estacionamento

Uma câmera lê a placa, e a cancela só abre se ela for válida.

### Base

Crie `validar_placa(placa)`. As barreiras, **nesta ordem**:

| Ordem | Regra | Mensagem do `ValueError` |
|---|---|---|
| 1 | Vazia ou só com espaços | `Placa vazia` |
| 2 | Precisa ter 7 caracteres | `Placa deve ter 7 caracteres` |
| 3 | Não pode ter `-`, `.`, espaço, `/` nem `@`. Use `any` | `Placa contém caractere proibido` |

Se passar, devolve a placa. Depois, percorra a lista abaixo com `for`, sem deixar o programa parar:

| Placa | Resultado esperado |
|---|---|
| `"ABC1D23"` | `ABC1D23` |
| `""` | `Placa vazia` |
| `"       "` (7 espaços) | `Placa vazia` |
| `"ABC-1234"` | `Placa deve ter 7 caracteres` |
| `"ABC-123"` | `Placa contém caractere proibido` |
| `"ABC12"` | `Placa deve ter 7 caracteres` |

### +1. Todos os erros de uma vez

O `raise` mostra só o primeiro erro. Crie `listar_erros(placa)`, que devolve uma `list` com **todas** as mensagens, sem `raise`:

| Placa | Resultado esperado |
|---|---|
| `"ABC1D23"` | `[]` |
| `"ABC-1234"` | `['Placa deve ter 7 caracteres', 'Placa contém caractere proibido']` |
| `""` | `['Placa vazia', 'Placa deve ter 7 caracteres']` |

### +2. O seu próprio tipo de erro

**Peça nova.** Você pode criar um tipo de erro, filho de outro:

```python
class SaldoInsuficiente(ValueError):
    pass
```

Crie `PlacaInvalida` como filha de `ValueError` e troque os `raise`. **Não mexa no `except ValueError`.**

**Responda em comentário:** por que o `except` antigo continua funcionando? Que vantagem existe em ter um tipo próprio?

Expliações próprias:
O raise interrompe o fluxo normal da função quando uma exceção não é tratada ali.
"ABC-1234":
1. A função verifica o tamanho.
2. Percebe que são 8 caracteres.
3. Executa raise.
4. Interrompe a função.
---

## Atividade 2. Termômetros

Cada sensor manda as leituras como texto, e o programa calcula a média.

### Base

Escreva três funções, uma chamando a outra:

| Função | O que faz |
|---|---|
| `converter(texto)` | Devolve o `float` |
| `calcular_media(leituras)` | Converte cada leitura e devolve a média |
| `gerar_linha(sensor, leituras)` | Devolve `"Sala: 21.0"`, com 1 casa decimal |

```python
sensores = [
    ("Sala", ["20", "22"]),
    ("Forno", ["180", "erro"]),
    ("Porão", []),
    ("Horta", ["18", "20", "25"]),
]
```

1. Percorra a lista **sem nenhum `try`**.
2. Copie o traceback para um comentário e numere as linhas na ordem em que se lê.
3. Responda: em qual função o erro nasceu? Por quais ele passou?

### +1. O `try` no lugar certo

Agora, um sensor ruim não pode derrubar os outros. Use **um** `try`, com dois `except` de tipos diferentes:

```text
Sala: 21.0
Forno: leitura inválida
Porão: sem leituras
Horta: 21.0
```

Descubra o segundo tipo de erro rodando só o Porão e lendo o traceback.

**Responda em comentário:** em qual das três funções, ou fora delas, o `try` ficou? Por que não nas outras?

### +2. Traduzir sem perder a origem

**Peças novas:**

| Peça | Quando roda |
|---|---|
| `else` | Só se o `try` **não** teve erro |
| `finally` | **Sempre**, com erro ou não |
| `raise NovoErro(...) from erro` | Lança outro erro e guarda o original |

1. Crie a class `LeituraInvalida`, filha de `Exception`.
2. Em `converter`, capture o `ValueError` e lance `LeituraInvalida("Leitura inválida: erro") from erro`.
3. Rode uma vez sem capturar. O traceback terá **dois** blocos, ligados por esta frase: `The above exception was the direct cause of the following exception`.
4. No `for`, conte os sensores bons no `else` e os processados no `finally`. Esperado: `Bons: 2 | Processados: 4`.

**Compare com a API:** a rota faz algo parecido ao trocar `ValueError` por `HTTPException`. Qual é a vantagem de guardar a origem?

---

## Atividade 3. Biblioteca de músicas

**Antes desta:** responda à P1 do `Processo de aprendizado.md`. Esta atividade mostra a resposta.

### Base

Crie `nome_livre(nome, existentes)`. Se o nome já está na lista, põe ` (1)` antes da extensão:

| `nome` | `existentes` | Resultado esperado |
|---|---|---|
| `"rock.mp3"` | `[]` | `rock.mp3` |
| `"rock.mp3"` | `["rock.mp3"]` | `rock (1).mp3` |
| `"ao.vivo.mp3"` | `["ao.vivo.mp3"]` | `ao.vivo (1).mp3` |
| `"demo"` | `["demo"]` | `demo (1)` |

### +1. Quantos forem precisos

**Peça nova.** O `while` repete enquanto a condição for verdadeira. Use quando você não sabe quantas voltas serão:

```python
tentativa = 1
while tentativa < 4:
    print(tentativa)
    tentativa += 1
```

Faça a função procurar até achar um nome livre:

| `nome` | `existentes` | Resultado esperado |
|---|---|---|
| `"rock.mp3"` | `["rock.mp3", "rock (1).mp3"]` | `rock (2).mp3` |
| `"rock.mp3"` | `["rock.mp3", "rock (2).mp3"]` | `rock (1).mp3` |

### +2. Mil músicas e os casos estranhos

1. Adicione 1.000 vezes a música `"rock.mp3"`, guardando cada nome gerado. A última deve ser `rock (999).mp3`, sem nenhum nome repetido.
2. Troque a `list` de existentes por um `set` e meça as duas versões com `time.perf_counter()`. Pesquise: por que `in` é mais rápido em um `set`?
3. O que sai com `".mp3"` já existente? Decida se esse resultado é aceitável e escreva o motivo, como em um relato de teste.

---

## Atividade 4. Reservas de hotel

Aqui você grava em um banco **de verdade**, o SQLite, o mesmo tipo da API. Ele já vem com o Python.

**Peças novas:**

```python
import sqlite3

conexao = sqlite3.connect("hotel.db")
conexao.execute(
    "CREATE TABLE IF NOT EXISTS reservas ("
    "id INTEGER PRIMARY KEY, hospede TEXT, quarto INTEGER, cancelada INTEGER DEFAULT 0)"
)
conexao.execute("INSERT INTO reservas (hospede, quarto) VALUES (?, ?)", ("Ana", 101))
linhas = conexao.execute("SELECT * FROM reservas").fetchall()
conexao.commit()
conexao.close()
```

| Peça | O que faz |
|---|---|
| `?` | Lugar do valor. O banco preenche com segurança |
| `.fetchone()` | Uma linha, ou `None`. É parecido com o `.first()` da API |
| `.fetchall()` | Todas as linhas |

### Base

1. Crie a tabela, insira a Ana no 101 **sem** `commit` e feche. Abra de novo e liste: deve sair `[]`.
2. Repita **com** `commit`: deve sair `[(1, 'Ana', 101, 0)]`.
3. Responda em comentário: o que o `commit` fez?

Para recomeçar do zero, apague só o arquivo `hotel.db`, criado pela atividade.

### +1. As regras

Crie `reservar(conexao, hospede, quarto)`, **sem** `commit` dentro:

| Situação | Resultado esperado |
|---|---|
| Nome vazio ou só com espaços | `ValueError`: `Nome vazio` |
| Quarto com reserva não cancelada | `ValueError`: `Quarto ocupado` |
| Quarto cuja reserva tem `cancelada = 1` | Reserva normalmente |

Marcar `cancelada = 1` em vez de apagar a linha é o mesmo que o `is_deleted` da API. Chama-se **soft delete**.

### +2. Tudo ou nada, e segurança

**a) Tudo ou nada.** Crie `reservar_grupo(conexao, reservas)`. Se uma falhar, nenhuma fica. Use `commit` no fim e `rollback` no `except`.

Com a Ana no 101, tente o grupo `[("Bia", 102), ("Caio", 103), ("Duda", 101)]`. Esperado: `Quarto ocupado`, e a tabela continua com **1** reserva.

**b) SQL injection.** É quando um texto digitado vira parte do comando do banco. Teste só no seu `hotel.db`:

```python
nome = "x' OR '1'='1"

conexao.execute(f"SELECT * FROM reservas WHERE hospede = '{nome}'").fetchall()
conexao.execute("SELECT * FROM reservas WHERE hospede = ?", (nome,)).fetchall()
```

Uma devolve **todas** as reservas. A outra devolve `[]`. Explique por quê, em comentário.

---

## Atividade 5. API da livraria

O modelo inteiro, com arquivos separados como no MockCloudDrive. Crie a pasta `atividade05`:

| Arquivo | Camada | Trabalho |
|---|---|---|
| `banco.py` | Conexão | Pronto abaixo |
| `regras.py` | Service | `cadastrar(conexao, titulo, ano)`. Não pode citar HTTP, status nem FastAPI |
| `api.py` | Schema e Controller | `LivroCriar`, rota `POST /livros`, `try/except` |
| `test_biblioteca.py` | Testes | Só no +2 |

`banco.py`, para copiar:

```python
import sqlite3


def conectar(arquivo="biblioteca.db"):
    conexao = sqlite3.connect(arquivo, check_same_thread=False)
    conexao.execute(
        "CREATE TABLE IF NOT EXISTS livros "
        "(id INTEGER PRIMARY KEY, titulo TEXT, ano INTEGER)"
    )
    return conexao


def get_db():
    conexao = conectar()
    try:
        yield conexao
    finally:
        conexao.close()
```

O `yield` entrega a conexão à rota e, quando ela termina, o `finally` fecha. É o que está por trás do `Depends(get_db)`.

### Base

Regras: título não vazio (`Título vazio`) e ano a partir de 1450 (`Ano inválido`). No schema, `titulo` é obrigatório, e `ano` tem padrão 2026.

Use o Python do `venv` do `mock_cloud_drive`, que já tem o FastAPI. Com esse `venv` ativado e dentro da pasta `atividade05`:

```bash
python -m uvicorn api:app --port 18700
```

A porta é 18700 para não bater com a da prova, 18600. Teste no Postman, em `POST http://127.0.0.1:18700/livros`:

| Body | Status | Resposta |
|---|---|---|
| `{"titulo": "Dom Casmurro", "ano": 1899}` | 201 | id, título e ano |
| `{"titulo": "Iracema"}` | 201 | `ano` 2026 |
| `{"titulo": "   "}` | 400 | `Título vazio` |
| `{"titulo": "Antigo", "ano": 1449}` | 400 | `Ano inválido` |
| `{"titulo": "X", "ano": "abc"}` | 422 | Barrado no schema |
| `{}` | 422 | Barrado no schema |

Antes de enviar cada um, diga **qual camada** vai responder.

### +1. Repetido é outro tipo de problema

**Peça nova.** O status **409 Conflict** diz: "o pedido está bem feito, mas bate com algo que já existe".

Crie `LivroRepetido`, filha de `ValueError`, e responda **409** com `Livro já cadastrado` quando o título já existir. Os outros erros continuam em 400.

**Atenção:** a ordem dos `except` decide se isso funciona. Teste também na ordem errada e anote o que muda.

### +2. O computador testa por você

**Peças novas:**

| Peça | O que faz |
|---|---|
| `assert` | Confere. Se for falso, o teste falha |
| `@pytest.fixture` | Prepara algo para os testes |
| `tmp_path` | Pasta temporária, nova a cada teste |
| `pytest.raises` | O teste passa **se** o erro acontecer |
| `@pytest.mark.parametrize` | Roda o mesmo teste com vários valores |

O começo de `test_biblioteca.py`:

```python
import pytest

from banco import conectar
from regras import cadastrar


@pytest.fixture
def db(tmp_path):
    conexao = conectar(tmp_path / "teste.db")
    yield conexao
    conexao.close()
```

Escreva:

1. Um teste do sucesso: o ano **1450** é aceito, e o id é 1.
2. Um teste com `parametrize` para as recusas: `""`, `"   "` e o ano **1449**. Confira a **mensagem**, com `match=`.
3. Um teste do título repetido.

```bash
python -m pytest -v
```

**A prova final:** troque `< 1450` por `<= 1450` em `regras.py` e rode de novo. Algum teste precisa falhar. Se todos passarem, seus testes não protegem o limite. Depois, desfaça a troca.

---

## Acompanhamento

| # | Base | +1 | +2 | O que foi difícil |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
