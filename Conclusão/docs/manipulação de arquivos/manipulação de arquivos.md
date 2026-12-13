# Manipulação de Arquivos em Python

Este guia mostra como ler, escrever e organizar arquivos em Python. Ele cobre:

- `open` e o bloco `with`;
- os modos de abertura e a codificação de caracteres (*encoding*);
- `pathlib`, `os` e `shutil`;
- o tratamento de exceções;
- arquivos CSV.

No final, mostra como testar código que usa arquivos com **arquivos reais**, numa pasta temporária. Os exemplos seguem as aulas do módulo 05 da DIO e corrigem os pontos com defeito.

## Sumário

1. [Por que manipular arquivos](#1-por-que-manipular-arquivos)
2. [Conceitos: arquivo, caminho e encoding](#2-conceitos-arquivo-caminho-e-encoding)
3. [Abrindo e fechando: open, close e with](#3-abrindo-e-fechando-open-close-e-with)
4. [Modos de abertura](#4-modos-de-abertura)
5. [Lendo arquivos](#5-lendo-arquivos)
6. [Escrevendo arquivos](#6-escrevendo-arquivos)
7. [Gerenciando arquivos e diretórios: pathlib, os e shutil](#7-gerenciando-arquivos-e-diretórios-pathlib-os-e-shutil)
8. [Tratamento de exceções](#8-tratamento-de-exceções)
9. [Arquivos CSV](#9-arquivos-csv)
10. [Correção das anotações e do material da DIO](#10-correção-das-anotações-e-do-material-da-dio)
11. [Testando código que usa arquivos](#11-testando-código-que-usa-arquivos)
12. [Comparação com Java](#12-comparação-com-java)
13. [Tabela-resumo](#13-tabela-resumo)

> **Como rodar os exemplos:** todos os blocos usam a pasta `dados-exemplo`, criada no diretório atual pelo bloco da seção 3. Rode os blocos **na ordem**, num terminal (`python`) ou num arquivo `.py`. Os resultados foram conferidos no Python 3.13, em Linux. Os pontos que mudam no Windows estão indicados.

---

## 1. Por que manipular arquivos

Tudo o que um programa guarda em variáveis fica na **memória RAM**, que é apagada quando o programa termina. Para que os dados sobrevivam ao fechamento do programa, eles precisam ir para um **armazenamento persistente**: disco, SSD ou nuvem. Gravar e ler arquivos é a forma mais básica de fazer isso.

**Exemplo cotidiano:** um caixa de banco. Se os depósitos e saques ficassem só na memória, cada reinício do sistema apagaria os saldos. Por isso, cada operação é gravada.

| Onde os dados ficam | Sobrevivem ao fechar o programa? | Exemplo |
|---|---|---|
| Variáveis (memória RAM) | Não | `saldo = 100` |
| Arquivos | Sim | `extrato.csv`, `config.json`, `app.log` |
| Banco de dados | Sim | PostgreSQL, SQLite |

> Bancos reais guardam transações em **bancos de dados**, e não em arquivos soltos. Um banco de dados também é feito de arquivos por baixo, mas acrescenta acesso simultâneo, transações e recuperação de falhas. Arquivos simples são adequados para logs, configurações, relatórios, importação e exportação, e massa de teste.

### 1.1 Em testes de software

| Uso | Exemplo |
|---|---|
| Massa de teste | Ler cenários de um `casos.csv` |
| Evidências | Gravar resultados, capturas de tela e relatórios |
| Logs | Ler o `app.log` para procurar erros após um teste |
| Configuração | URLs e usuários de teste em `config.json` |
| Testar importação e exportação | O sistema gera um CSV, e o teste confere o conteúdo |

---

## 2. Conceitos: arquivo, caminho e encoding

| Termo | Significado |
|---|---|
| **Arquivo** | Sequência de bytes gravada no armazenamento, identificada por um nome e um caminho |
| **Arquivo de texto** | Bytes que representam caracteres segundo um *encoding*: `.txt`, `.csv`, `.json`, `.py` |
| **Arquivo binário** | Bytes com formato próprio, que não são lidos como texto: `.png`, `.pdf`, `.xlsx` |
| **Caminho absoluto** | Endereço completo desde a raiz: `C:\Users\Ana\dados.txt` ou `/home/ana/dados.txt` |
| **Caminho relativo** | Endereço a partir do **diretório atual** (*working directory*): `dados/extrato.txt` |
| **Encoding** | Tabela que converte caracteres em bytes e vice-versa: UTF-8, cp1252, latin-1 |

**Diretório atual:** é a pasta de onde o programa foi **executado**, e não necessariamente a pasta do arquivo `.py`. Um caminho relativo pode funcionar no terminal e falhar ao rodar pelo botão do VS Code. Para caminhos relativos ao próprio script, use `Path(__file__).parent` (seção 7).

### 2.1 Encoding: o problema dos acentos

Um mesmo texto vira bytes diferentes conforme o encoding:

| Texto | UTF-8 | cp1252 (padrão antigo do Windows) |
|---|---|---|
| `ã` | 2 bytes: `C3 A3` | 1 byte: `E3` |

Ler com um encoding diferente do usado na gravação causa dois tipos de problema (testados):

| Gravado em | Lido como | Resultado |
|---|---|---|
| UTF-8 | cp1252 | **Sem erro**, mas com o texto corrompido: `João` vira `JoÃ£o` (*mojibake*) |
| cp1252 | UTF-8 | `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe3...` |

**No Windows**, quando `encoding` não é informado, o Python usa o encoding regional do sistema, normalmente **cp1252** em português. No Linux e no macOS, o padrão costuma ser UTF-8. Por isso, o mesmo código pode funcionar numa máquina e corromper acentos em outra.

**Regra:** sempre informe `encoding="utf-8"` ao abrir arquivos de texto. A partir do Python 3.15, o UTF-8 passa a ser o padrão em todos os sistemas (PEP 686). Até o 3.14, no Windows, o padrão continua sendo o encoding regional. Como o mesmo código pode rodar em versões diferentes (sua máquina, servidor, CI), o `encoding` explícito é a única forma de garantir o resultado.

---

## 3. Abrindo e fechando: open, close e with

### 3.1 open e close

```python
from pathlib import Path

PASTA = Path("dados-exemplo")
PASTA.mkdir(exist_ok=True)          # cria a pasta, sem erro se ela já existir

arquivo = open(PASTA / "exemplo.txt", "w", encoding="utf-8")
arquivo.write("Olá, arquivo!\n")
arquivo.close()                     # grava o que estava no buffer e libera o arquivo

assert arquivo.closed
```

`open(caminho, modo, encoding=...)` devolve um **objeto arquivo** (*file object*). Os parâmetros mais usados:

| Parâmetro | Exemplo | Para que serve |
|---|---|---|
| `file` | `PASTA / "exemplo.txt"` | Caminho do arquivo (`str` ou `Path`) |
| `mode` | `"r"`, `"w"`, `"a"` | O que será feito (seção 4). Padrão: `"r"` |
| `encoding` | `"utf-8"` | Como converter texto em bytes (seção 2.1) |
| `newline` | `""` | Controle de quebras de linha. Obrigatório para CSV (seção 9) |

### 3.2 Por que fechar

| Sem `close()` | Consequência |
|---|---|
| O texto fica no **buffer** (área temporária na memória) | Parte do conteúdo pode não chegar ao disco |
| O arquivo fica **bloqueado** pelo programa | No Windows, outro programa (ou o próprio código) não consegue renomear nem apagar o arquivo |
| Cada arquivo aberto ocupa um recurso do sistema | Em laços com milhares de arquivos, o sistema recusa novas aberturas |

### 3.3 Bloco with (a forma recomendada)

```python
with open(PASTA / "exemplo.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
# aqui o arquivo já está fechado, mesmo que tenha ocorrido erro dentro do bloco

assert arquivo.closed
assert conteudo == "Olá, arquivo!\n"
```

O `with` chama `close()` automaticamente ao sair do bloco, **inclusive quando ocorre uma exceção**:

```python
try:
    with open(PASTA / "exemplo.txt", encoding="utf-8") as arquivo:
        raise RuntimeError("erro no meio do processamento")
except RuntimeError:
    pass

assert arquivo.closed   # fechado mesmo com o erro
```

**Exemplo cotidiano:** a porta de um banheiro com mola. Não importa como você saia, se com calma ou com pressa, ela fecha sozinha. Com `open`/`close` manual, a porta só fecha se você lembrar, e uma saída apressada (uma exceção antes do `close()`) deixa a porta aberta.

O objeto que funciona com `with` é chamado de **gerenciador de contexto** (*context manager*). Ele tem os métodos `__enter__` (executado na entrada) e `__exit__` (executado na saída, sempre).

---

## 4. Modos de abertura

| Modo | Nome | Se o arquivo **não existe** | Se o arquivo **existe** | Posição inicial |
|---|---|---|---|---|
| `"r"` | Leitura (*read*) | `FileNotFoundError` | Lê | Início |
| `"w"` | Escrita (*write*) | Cria | ⚠️ **Apaga todo o conteúdo** e escreve do zero | Início |
| `"a"` | Anexar (*append*) | Cria | Mantém o conteúdo e escreve no fim | Fim |
| `"x"` | Criação exclusiva | Cria | `FileExistsError` (protege contra sobrescrever) | Início |

Modificadores que se combinam com os modos acima:

| Modificador | Significado | Exemplo |
|---|---|---|
| `t` | Texto (padrão) | `"rt"` = `"r"` |
| `b` | Binário: lê e escreve `bytes`, sem encoding | `"rb"` para imagens e PDFs |
| `+` | Leitura **e** escrita | `"r+"`: lê e escreve sem apagar. `"w+"`: apaga e permite ler |

```python
caminho = PASTA / "modos.txt"

with open(caminho, "w", encoding="utf-8") as f:
    f.write("primeira\n")
with open(caminho, "a", encoding="utf-8") as f:
    f.write("segunda\n")                      # anexa no fim
assert caminho.read_text(encoding="utf-8") == "primeira\nsegunda\n"

with open(caminho, "w", encoding="utf-8") as f:
    f.write("nova\n")                         # "w" apagou as duas linhas anteriores
assert caminho.read_text(encoding="utf-8") == "nova\n"

try:
    open(caminho, "x", encoding="utf-8")       # já existe
    raise AssertionError("deveria ter lançado FileExistsError")
except FileExistsError:
    pass

try:
    open(caminho, "R")                         # modos são minúsculos
    raise AssertionError("deveria ter lançado ValueError")
except ValueError as erro:
    assert "invalid mode" in str(erro)
```

**Exemplo cotidiano:** um caderno.
- `"r"` é só ler.
- `"a"` é continuar escrevendo na próxima página em branco.
- `"w"` é **arrancar todas as páginas** e começar de novo.
- `"x"` é "só escreva se o caderno for novo".

O modo errado é a causa mais comum de perda de dados. Um log aberto com `"w"` em vez de `"a"` perde todo o histórico a cada execução.

---

## 5. Lendo arquivos

Preparando um arquivo de exemplo:

```python
lorem = PASTA / "lorem.txt"
lorem.write_text("linha 1\nlinha 2\nlinha 3\n", encoding="utf-8")
```

### 5.1 Os métodos de leitura

| Método | Retorna | Memória | Quando usar |
|---|---|---|---|
| `read()` | Todo o conteúdo como **uma `str`** | Arquivo inteiro | Arquivos pequenos |
| `read(n)` | Os próximos `n` caracteres | `n` caracteres | Ler em partes |
| `readline()` | **A próxima linha**, com o `\n` | Uma linha | Ler a primeira linha (cabeçalho), controle manual |
| `readlines()` | **Uma `list`** com todas as linhas, cada uma com `\n` | Arquivo inteiro | Precisa das linhas em lista (índice, `len`) |
| `for linha in arquivo` | Uma linha por volta do laço | Uma linha | ✅ Arquivos de qualquer tamanho, como logs |

```python
with open(lorem, encoding="utf-8") as f:
    assert f.read() == "linha 1\nlinha 2\nlinha 3\n"
    assert f.read() == ""                 # a posição ficou no fim: nada mais a ler

with open(lorem, encoding="utf-8") as f:
    assert f.readline() == "linha 1\n"    # uma linha por chamada
    assert f.readline() == "linha 2\n"

with open(lorem, encoding="utf-8") as f:
    assert f.readlines() == ["linha 1\n", "linha 2\n", "linha 3\n"]

with open(lorem, encoding="utf-8") as f:
    linhas = [linha.rstrip("\n") for linha in f]   # o arquivo é um iterador
assert linhas == ["linha 1", "linha 2", "linha 3"]
```

### 5.2 Pontos importantes

| Ponto | Detalhe |
|---|---|
| **Posição (cursor)** | O arquivo tem um cursor que avança a cada leitura. Depois de `read()`, um segundo `read()` devolve `""`. Para voltar ao início: `f.seek(0)` |
| **Fim do arquivo** | `readline()` devolve `""` (texto vazio) no fim. Uma linha em branco no meio do arquivo devolve `"\n"`, que não é vazio |
| **`\n` no fim das linhas** | `readline`, `readlines` e o `for` mantêm o `\n`. Remova com `.rstrip("\n")` ou `.strip()` |
| **O arquivo é um iterador** | `for linha in arquivo` lê uma linha por vez, sem carregar tudo, que é a mesma ideia do guia [Iteradores](../iteradores-python/iteradores.md). E, como todo iterador, se esgota |
| **Atalho do `pathlib`** | `Path(...).read_text(encoding="utf-8")` abre, lê tudo e fecha numa linha |

**Exemplo cotidiano:** ler um livro com marcador de página. `read()` lê do marcador até o fim e deixa o marcador na última página, então uma segunda leitura não encontra nada. `seek(0)` leva o marcador de volta para a primeira página.

---

## 6. Escrevendo arquivos

| Método | Recebe | Acrescenta `\n` sozinho? | Retorna |
|---|---|---|---|
| `write(texto)` | Uma `str` | **Não** | Quantidade de caracteres escritos |
| `writelines(lista)` | Um iterável de `str` | **Não** (o nome engana) | `None` |
| `print(..., file=f)` | Qualquer valor | Sim, como o `print` normal | `None` |

```python
saida = PASTA / "escrita.txt"

with open(saida, "w", encoding="utf-8") as f:
    quantidade = f.write("Escrevendo dados em um novo arquivo.\n")
    f.writelines(["escrevendo\n", "um\n", "novo\n", "texto\n"])
    print("linha com print", file=f)

assert quantidade == 37
assert saida.read_text(encoding="utf-8").splitlines() == [
    "Escrevendo dados em um novo arquivo.",
    "escrevendo",
    "um",
    "novo",
    "texto",
    "linha com print",
]

# writelines NÃO separa as linhas: sem \n, tudo fica grudado
with open(saida, "w", encoding="utf-8") as f:
    f.writelines(["a", "b", "c"])
assert saida.read_text(encoding="utf-8") == "abc"
```

### 6.1 Escrevendo a partir de dados

```python
movimentos = [("depósito", 100.0), ("saque", 30.5), ("depósito", 12.25)]

extrato = PASTA / "extrato.txt"
with open(extrato, "w", encoding="utf-8") as f:
    f.writelines(f"{tipo};{valor:.2f}\n" for tipo, valor in movimentos)   # expressão geradora

assert extrato.read_text(encoding="utf-8") == "depósito;100.00\nsaque;30.50\ndepósito;12.25\n"
```

### 6.2 Atalho do pathlib

```python
nota = PASTA / "nota.txt"
nota.write_text("Conteúdo completo de uma vez.\n", encoding="utf-8")   # equivale a open + "w" + write + close
assert nota.read_text(encoding="utf-8") == "Conteúdo completo de uma vez.\n"
```

`write_text` sempre usa o modo `"w"` e **sobrescreve** o arquivo. Para anexar, use `open(..., "a")`.

---

## 7. Gerenciando arquivos e diretórios: pathlib, os e shutil

| Módulo | Papel | Estilo |
|---|---|---|
| `pathlib` | Representar caminhos e fazer operações simples | Orientado a objetos: `Path("a") / "b"` |
| `os` | Funções do sistema operacional (renomear, remover, listar) | Funções com caminhos em `str` ou `Path` |
| `shutil` | Operações de alto nível: copiar, mover, apagar pastas inteiras | Funções |

`pathlib` é a forma moderna recomendada para caminhos. `os` e `shutil` continuam úteis, e aparecem muito em código existente.

### 7.1 Código da aula (`3_os_shutil.py`)

```python
import os
import shutil
from pathlib import Path

ROOT_PATH = Path(__file__).parent

# os.mkdir(ROOT_PATH / "novo-diretorio")

arquivo = open(ROOT_PATH / "novo.txt", "w")
arquivo.close()

os.rename(ROOT_PATH / "novo.txt", ROOT_PATH / "alterado.txt")
```

| Linha | O que faz |
|---|---|
| `Path(__file__).parent` | A pasta onde está o **script**, independente de onde o programa foi executado. `__file__` só existe em arquivos `.py`, não no terminal interativo |
| `ROOT_PATH / "novo.txt"` | O operador `/` junta partes do caminho com o separador correto do sistema (`\` no Windows, `/` no Linux) |
| `os.mkdir(...)` comentado | Criaria a pasta. Comentar evita o `FileExistsError` na segunda execução (ver 7.3) |
| `open(..., "w")` + `close()` | Cria um arquivo vazio |
| `os.rename(origem, destino)` | Renomeia `novo.txt` para `alterado.txt` |

O arquivo completo da aula tem um defeito de ordem, detalhado na seção 10.2.

### 7.2 Operações comuns

```python
import shutil

origem = PASTA / "relatorio.txt"
origem.write_text("dados\n", encoding="utf-8")

# Informações
assert origem.exists() and origem.is_file()
assert origem.name == "relatorio.txt" and origem.stem == "relatorio" and origem.suffix == ".txt"
assert origem.parent == PASTA

# Pastas: parents=True cria as intermediárias; exist_ok=True não reclama se já existir
destino_dir = PASTA / "arquivados" / "2026"
destino_dir.mkdir(parents=True, exist_ok=True)

# Renomear
renomeado = origem.rename(PASTA / "relatorio-final.txt")
assert renomeado.exists() and not origem.exists()

# Copiar (o original continua) e mover (o original deixa de existir)
copia = shutil.copy(renomeado, destino_dir / "copia.txt")
movido = shutil.move(renomeado, destino_dir / "relatorio-final.txt")
assert Path(copia).exists() and Path(movido).exists() and not renomeado.exists()

# Listar arquivos por padrão
assert sorted(p.name for p in destino_dir.glob("*.txt")) == ["copia.txt", "relatorio-final.txt"]

# Remover um arquivo
Path(copia).unlink()
assert not Path(copia).exists()
```

| Tarefa | `pathlib` | `os` / `shutil` |
|---|---|---|
| Juntar caminhos | `Path("a") / "b.txt"` | `os.path.join("a", "b.txt")` |
| Existe? | `p.exists()` | `os.path.exists(p)` |
| Criar pasta | `p.mkdir(parents=True, exist_ok=True)` | `os.makedirs(p, exist_ok=True)` |
| Renomear | `p.rename(novo)` | `os.rename(p, novo)` |
| Remover arquivo | `p.unlink()` | `os.remove(p)` |
| Remover pasta **vazia** | `p.rmdir()` | `os.rmdir(p)` |
| Remover pasta **com conteúdo** | — | `shutil.rmtree(p)` ⚠️ apaga tudo, sem lixeira |
| Copiar arquivo | — | `shutil.copy(origem, destino)` |
| Mover | `p.rename(...)` (mesmo disco) | `shutil.move(origem, destino)` (qualquer disco) |
| Listar | `p.iterdir()`, `p.glob("*.csv")` | `os.listdir(p)` |
| Ler / escrever tudo | `p.read_text()` / `p.write_text()` | — |

> ⚠️ `shutil.rmtree` e `unlink` apagam **definitivamente**, sem passar pela lixeira. Em scripts de limpeza, confira o caminho antes, por exemplo com um `print` ou um `assert` de que a pasta é a esperada.

### 7.3 Por que usar `exist_ok=True`

```python
nova = PASTA / "novo-diretorio"
nova.mkdir(exist_ok=True)
nova.mkdir(exist_ok=True)       # segunda execução: sem erro

try:
    nova.mkdir()                 # sem exist_ok: FileExistsError
    raise AssertionError("deveria ter lançado FileExistsError")
except FileExistsError:
    pass
```

Um script que cria pastas precisa funcionar **mais de uma vez**. Essa propriedade se chama **idempotência**: executar de novo deixa o sistema no mesmo estado, sem erro.

---

## 8. Tratamento de exceções

### 8.1 Hierarquia

Quase todos os erros de arquivo são **subclasses de `OSError`**. `IOError` é só um **outro nome** para `OSError` desde o Python 3.3 (`IOError is OSError` → `True`).

```text
Exception
├── OSError  (= IOError)
│   ├── FileNotFoundError      arquivo ou pasta não existe
│   ├── FileExistsError        já existe (mkdir, modo "x")
│   ├── PermissionError        sem permissão; arquivo bloqueado (Windows)
│   ├── IsADirectoryError      tentou abrir uma pasta como arquivo
│   └── NotADirectoryError     usou um arquivo onde se esperava pasta
└── ValueError
    └── UnicodeError
        └── UnicodeDecodeError encoding errado na leitura
```

| Exceção | Situação típica |
|---|---|
| `FileNotFoundError` | Caminho errado, arquivo apagado, diretório atual diferente do esperado |
| `PermissionError` | Arquivo somente leitura, pasta do sistema, arquivo **aberto no Excel** (Windows) |
| `IsADirectoryError` | `open("minha-pasta")` no Linux/macOS. **No Windows, a mesma situação lança `PermissionError`** (comportamento do Windows, não testado aqui) |
| `UnicodeDecodeError` | Arquivo em cp1252 lido como UTF-8. **Não** é `OSError`: um `except OSError` não captura |
| `FileExistsError` | `mkdir` sem `exist_ok`, modo `"x"` |

### 8.2 Ordem dos except: do mais específico para o mais genérico

O Python testa os `except` **de cima para baixo** e para no primeiro que combina. Como `FileNotFoundError` **é** um `OSError`, um `except OSError` colocado antes capturaria tudo, e os específicos nunca executariam.

```python
def ler_texto(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return arquivo.read()
    except FileNotFoundError as exc:
        return f"Arquivo não encontrado: {exc.filename}"
    except IsADirectoryError as exc:
        return f"É uma pasta, não um arquivo: {exc.filename}"
    except PermissionError as exc:
        return f"Sem permissão: {exc.filename}"
    except UnicodeDecodeError as exc:
        return f"Encoding incompatível: {exc.reason} (byte {exc.start})"
    except OSError as exc:                       # qualquer outro erro de E/S
        return f"Erro ao abrir o arquivo: {exc}"


assert ler_texto(PASTA / "nao-existe.txt").startswith("Arquivo não encontrado")
assert ler_texto(PASTA).startswith("É uma pasta")                 # no Windows: "Sem permissão"

(PASTA / "cp1252.txt").write_text("João\n", encoding="cp1252")   # arquivo real em cp1252
assert ler_texto(PASTA / "cp1252.txt") == "Encoding incompatível: invalid continuation byte (byte 2)"
```

### 8.3 Capturando as mensagens da exceção

| Atributo | Exemplo (`FileNotFoundError`) | Uso |
|---|---|---|
| `str(exc)` | `[Errno 2] No such file or directory: 'dados-exemplo/nao-existe.txt'` | Mensagem completa para log |
| `exc.errno` | `2` | Código numérico do erro do sistema |
| `exc.strerror` | `No such file or directory` | Descrição sem o caminho |
| `exc.filename` | `dados-exemplo/nao-existe.txt` | Qual arquivo causou o erro |

```python
try:
    open(PASTA / "nao-existe.txt", encoding="utf-8")
except FileNotFoundError as exc:
    assert exc.errno == 2
    assert exc.strerror == "No such file or directory"
    assert str(exc.filename).endswith("nao-existe.txt")
```

No Windows, o texto de `strerror` pode vir traduzido conforme o idioma do sistema. Em testes, compare o **tipo** da exceção ou o `errno`, e não o texto.

### 8.4 Boas práticas

| Prática | Motivo |
|---|---|
| Capturar a exceção **específica** que você sabe tratar | `except Exception` esconde defeitos inesperados |
| Não usar `except:` sem tipo | Captura até `KeyboardInterrupt` (Ctrl+C) |
| Mostrar o caminho na mensagem (`exc.filename`) | "Arquivo não encontrado" sem o caminho não ajuda a corrigir |
| Usar `with` dentro do `try` | O arquivo fecha mesmo quando o erro acontece na leitura |

---

## 9. Arquivos CSV

**CSV** (*Comma-Separated Values*) é um arquivo de texto com uma linha por registro e campos separados por um **delimitador** (normalmente `,`). O módulo `csv` da biblioteca padrão trata os casos difíceis automaticamente: campos com vírgula, aspas e quebras de linha dentro do valor.

Por que não usar `linha.split(",")`:

| Linha do CSV | `split(",")` | Módulo `csv` |
|---|---|---|
| `1,Maria` | `['1', 'Maria']` ✅ | `['1', 'Maria']` ✅ |
| `2,"Silva, João"` | `['2', '"Silva', ' João"']` ❌ | `['2', 'Silva, João']` ✅ |

### 9.1 Escrevendo e lendo com writer/reader

```python
import csv

usuarios = PASTA / "usuarios.csv"

with open(usuarios, "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["id", "nome"])                            # uma linha
    escritor.writerows([["1", "Maria"], ["2", "Silva, João"]])   # várias linhas

with open(usuarios, newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    cabecalho = next(leitor)              # o leitor é um iterador: next() pega a 1ª linha
    linhas = list(leitor)                 # o restante

assert cabecalho == ["id", "nome"]
assert linhas == [["1", "Maria"], ["2", "Silva, João"]]   # a vírgula dentro do nome foi preservada
```

### 9.2 DictReader e DictWriter: acesso pelo nome da coluna

```python
with open(usuarios, newline="", encoding="utf-8") as arquivo:
    registros = list(csv.DictReader(arquivo))   # usa a 1ª linha como nomes das colunas

assert registros[0] == {"id": "1", "nome": "Maria"}
assert registros[1]["nome"] == "Silva, João"

contas = PASTA / "contas.csv"
with open(contas, "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=["conta", "saldo"])
    escritor.writeheader()
    escritor.writerow({"conta": "001", "saldo": 150.5})

assert contas.read_text(encoding="utf-8").splitlines() == ["conta,saldo", "001,150.5"]
```

| | `reader` / `writer` | `DictReader` / `DictWriter` |
|---|---|---|
| Cada linha é | `list` | `dict` |
| Acesso | Por posição: `linha[1]` | Por nome: `linha["nome"]` |
| Se a ordem das colunas mudar | Quebra silenciosamente (lê a coluna errada) | Continua funcionando |
| Recomendado | CSVs sem cabeçalho | ✅ CSVs com cabeçalho |

**Todos os valores lidos são `str`**, inclusive números (`"1"`, `"150.5"`). Converta explicitamente: `int(linha["id"])`, `float(linha["saldo"])`.

### 9.3 Os parâmetros que evitam defeitos

| Parâmetro | Por quê |
|---|---|
| `newline=""` | O módulo `csv` controla as quebras de linha sozinho (grava `\r\n`). Sem esse parâmetro, **no Windows** aparecem linhas em branco entre os registros (comportamento documentado no módulo `csv`, não testado aqui) |
| `encoding="utf-8"` | Mesmo motivo da seção 2.1. Um `"João"` vira `"JoÃ£o"` se o encoding de leitura for outro |
| `delimiter=";"` | O Excel em português usa `;` como separador, porque a vírgula é o separador decimal |
| `encoding="utf-8-sig"` | Para arquivos gerados ou lidos pelo Excel, que usa o **BOM** (*Byte Order Mark*, 3 bytes invisíveis no início que identificam o UTF-8) |

### 9.4 CSV do Excel brasileiro: `;` e BOM

```python
planilha = PASTA / "excel.csv"

# Gravando para o Excel abrir corretamente com acentos
with open(planilha, "w", newline="", encoding="utf-8-sig") as arquivo:
    csv.writer(arquivo, delimiter=";").writerows([["nome", "saldo"], ["João", "1.234,50"]])

assert planilha.read_bytes().startswith(b"\xef\xbb\xbf")        # o BOM está lá

# Ler com "utf-8" comum deixa o BOM grudado no nome da 1ª coluna
with open(planilha, newline="", encoding="utf-8") as arquivo:
    assert next(csv.reader(arquivo, delimiter=";"))[0] == "\ufeffnome"   # row["nome"] daria KeyError

# Ler com "utf-8-sig" remove o BOM
with open(planilha, newline="", encoding="utf-8-sig") as arquivo:
    linha = next(csv.DictReader(arquivo, delimiter=";"))
assert linha == {"nome": "João", "saldo": "1.234,50"}

# Converter o número no formato brasileiro
saldo = float(linha["saldo"].replace(".", "").replace(",", "."))
assert saldo == 1234.5
```

O `KeyError` causado pelo BOM é um defeito comum e difícil de enxergar. O nome da coluna **parece** `nome` quando impresso, mas começa com um caractere invisível.

### 9.5 Linhas incompletas

```python
irregular = PASTA / "irregular.csv"
irregular.write_text("id,nome\n1\n2,Ana,extra\n", encoding="utf-8")

with open(irregular, newline="", encoding="utf-8") as arquivo:
    registros = list(csv.DictReader(arquivo))

assert registros[0] == {"id": "1", "nome": None}               # coluna faltando vira None
assert registros[1] == {"id": "2", "nome": "Ana", None: ["extra"]}   # sobras vão para a chave None
```

O `DictReader` **não lança erro** para linhas com colunas a menos ou a mais. Se a regra de negócio exige linhas completas, valide explicitamente.

---

## 10. Correção das anotações e do material da DIO

### 10.1 Anotações

| Anotação | Situação | Correção |
|---|---|---|
| "Container no computador onde as informações são armazenadas" | ✅ Ideia certa | Mais preciso: uma sequência de **bytes** gravada em armazenamento persistente, identificada por nome e caminho. Texto ou binário, conforme o conteúdo |
| "Sempre feche um arquivo" | ✅ Correto | A forma recomendada é o `with`, que fecha sozinho, inclusive com erro |
| `R`, `w`, `a` | ⚠️ Maiúscula | Os modos são **minúsculos**: `open(..., "R")` lança `ValueError: invalid mode: 'R'` (testado) |
| "w → gravação" | ⚠️ Incompleto | O `"w"` **apaga o conteúdo existente** antes de gravar. Para acrescentar, use `"a"` |
| Modos listados | Faltou | `"x"` (só cria se não existir), `"b"` (binário) e `"+"` (ler e escrever) |
| "Usando o método R" | Termo | `"r"` é um **modo**, e não um método. Os métodos de leitura são `read`, `readline` e `readlines` |
| "readline → lê uma linha vez" | ✅ Ideia certa | Lê **a próxima** linha (mantém o `\n`) e devolve `""` no fim do arquivo |
| "readlines → retorna uma lista com linhas" | ✅ Correto | Cada item mantém o `\n` |
| `read` sem descrição | Completado | Lê o arquivo inteiro como uma única `str` |
| `from path import path` | ❌ Erro | `from pathlib import Path`. O módulo é `pathlib` e a classe é `Path`, com P maiúsculo |
| "IOError" na lista | ⚠️ Desatualizado | É só outro nome para `OSError` desde o Python 3.3. Prefira `OSError` |
| "excessão", "fehcar", "depositos", "metodo", "proprio" | Ortografia | exceção, fechar, depósitos, método, próprio |
| "Bloco with garante fechar o arquivo quando houver algum erro" | ✅ Correto | E também quando **não** há erro: o `with` sempre fecha ao sair do bloco |
| Exemplo de CSV sem `newline` nem `encoding` | ⚠️ Incompleto | `open("example.csv", "r", newline="", encoding="utf-8")` (seção 9.3) |

### 10.2 Material da DIO (repositório `trilha-python-dio`, módulo 05)

| Aula | Ponto | Situação | Correção |
|---|---|---|---|
| `1_operacao_leitura.py` e `2_operacao_escrita.py` | Caminho absoluto da máquina do professor (`/home/guilherme/...`) | ⚠️ Não roda em outra máquina | `Path(__file__).parent / "lorem.txt"` |
| `1` e `2` | `open` sem `encoding` | ⚠️ Risco no Windows | `encoding="utf-8"` (seção 2.1) |
| `1` | `while len(linha := arquivo.readline()):` | Funciona | Mais simples: `for linha in arquivo:` |
| `3_os_shutil.py` | Ordem dos comandos: renomeia `novo.txt` → `alterado.txt`, **remove** `alterado.txt` e depois tenta `shutil.move("novo.txt", ...)` | 🐞 Defeito | `novo.txt` já não existe: `FileNotFoundError` (testado). O `move` precisaria vir antes do `rename`, ou o arquivo precisaria ser recriado |
| `3` | `os.mkdir(...)` sem verificação | 🐞 Falha na 2ª execução | `FileExistsError` (testado). Use `mkdir(exist_ok=True)` |
| `4_tratamento_erro.py` | `open` dentro do `try`, sem `with` nem `close` | ⚠️ Arquivo fica aberto | `with open(...)` dentro do `try` |
| `4` | `except IsADirectoryError` para abrir pasta | ⚠️ Depende do sistema | No Windows, a mesma situação lança `PermissionError` |
| `5_boas_praticas.py` | `with` + `encoding="utf-8"` + `except UnicodeDecodeError` | ✅ Correto | É o padrão recomendado |
| `6_csv.py` | Escrita e leitura com `newline=""` e `encoding="utf-8"` | ✅ Correto | — |
| `6` | Leitura com `DictReader` **sem** `encoding` | ⚠️ Inconsistente | No Windows, `"João"` (gravado em UTF-8 no mesmo script) seria lido como `"JoÃ£o"` |
| `6` | `except IOError` com a mensagem "Erro ao criar o arquivo" nos blocos de **leitura** | Detalhe | A mensagem não corresponde à operação |

---

## 11. Testando código que usa arquivos

O caminho mais confiável é testar com **arquivos reais**, numa pasta temporária criada só para o teste. O teste usa o sistema de arquivos de verdade e, ao terminar, a pasta é apagada automaticamente.

### 11.1 Função sob teste

```python
import csv
from pathlib import Path


def somar_saldos(caminho: Path) -> float:
    """Soma a coluna 'saldo' de um CSV com cabeçalho 'conta,saldo'."""
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        if leitor.fieldnames is None or "saldo" not in leitor.fieldnames:
            raise ValueError(f"coluna 'saldo' ausente em {caminho.name}")
        return sum(float(linha["saldo"]) for linha in leitor)
```

### 11.2 Testes com `tempfile.TemporaryDirectory`

```python
import tempfile

with tempfile.TemporaryDirectory() as pasta_temp:     # pasta real, apagada ao sair do with
    pasta = Path(pasta_temp)

    # Caso válido
    valido = pasta / "contas.csv"
    valido.write_text("conta,saldo\n001,100.50\n002,49.50\n", encoding="utf-8")
    assert somar_saldos(valido) == 150.0

    # Só cabeçalho: soma zero
    vazio = pasta / "so-cabecalho.csv"
    vazio.write_text("conta,saldo\n", encoding="utf-8")
    assert somar_saldos(vazio) == 0

    # Arquivo totalmente vazio: sem cabeçalho
    sem_nada = pasta / "vazio.csv"
    sem_nada.write_text("", encoding="utf-8")
    try:
        somar_saldos(sem_nada)
        raise AssertionError("deveria ter lançado ValueError")
    except ValueError:
        pass

    # Arquivo inexistente
    try:
        somar_saldos(pasta / "nao-existe.csv")
        raise AssertionError("deveria ter lançado FileNotFoundError")
    except FileNotFoundError:
        pass

    # Saldo não numérico
    invalido = pasta / "saldo-texto.csv"
    invalido.write_text("conta,saldo\n001,abc\n", encoding="utf-8")
    try:
        somar_saldos(invalido)
        raise AssertionError("deveria ter lançado ValueError")
    except ValueError:
        pass

assert not Path(pasta_temp).exists()   # a pasta temporária foi apagada
```

| Caso | Classe de teste |
|---|---|
| Arquivo com dados válidos | Caminho feliz |
| Só cabeçalho | Valor-limite: zero registros |
| Arquivo vazio | Entrada inválida: estrutura ausente |
| Arquivo inexistente | Erro de ambiente |
| Saldo `"abc"` | Dado inválido dentro de uma estrutura válida |

**Por que arquivos reais e uma pasta temporária:**
- o teste exercita o mesmo caminho do código em produção (`open`, encoding, `csv`);
- cada execução começa com uma pasta limpa, sem depender de arquivos que sobraram de testes anteriores;
- a limpeza é automática, mesmo quando o teste falha;
- no `pytest`, a mesma ideia é a *fixture* `tmp_path`, que entrega um `Path` para uma pasta temporária exclusiva de cada teste.

---

## 12. Comparação com Java

| Python | Java (`java.nio.file`) |
|---|---|
| `Path("dados") / "a.txt"` | `Path.of("dados", "a.txt")` ou `path.resolve("a.txt")` |
| `with open(...) as f:` | `try (var reader = Files.newBufferedReader(path)) { ... }` (*try-with-resources*) |
| `p.read_text(encoding="utf-8")` | `Files.readString(path, StandardCharsets.UTF_8)` |
| `p.write_text(texto, encoding="utf-8")` | `Files.writeString(path, texto, StandardCharsets.UTF_8)` |
| `for linha in arquivo:` | `Files.lines(path)` (Stream preguiçoso) |
| `f.readlines()` | `Files.readAllLines(path)` |
| Modo `"a"` | `StandardOpenOption.APPEND` |
| Modo `"x"` | `StandardOpenOption.CREATE_NEW` |
| `p.mkdir(parents=True, exist_ok=True)` | `Files.createDirectories(path)` |
| `shutil.copy` / `shutil.move` | `Files.copy` / `Files.move` |
| `OSError` e subclasses | `IOException`, `NoSuchFileException`, `AccessDeniedException` (exceções *checked*: o compilador obriga a tratar) |
| Módulo `csv` (biblioteca padrão) | Não há leitor de CSV na biblioteca padrão. Usam-se bibliotecas como OpenCSV ou Apache Commons CSV |
| `tempfile.TemporaryDirectory()` / `tmp_path` | `Files.createTempDirectory(...)` / `@TempDir` do JUnit 5 |
| Encoding padrão: o regional do sistema até o 3.14, UTF-8 a partir do 3.15 (PEP 686) | Encoding padrão UTF-8 desde o Java 18 (JEP 400) |

---

## 13. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Abrir | `open(caminho, modo, encoding="utf-8")` | Sempre informar o encoding |
| Fechar | `with open(...) as f:` | Fecha sozinho, mesmo com erro |
| Modos | `r`, `w`, `a`, `x` + `b`, `+` | `w` apaga o conteúdo. Modos são minúsculos |
| Ler tudo | `f.read()` / `p.read_text()` | Arquivos pequenos |
| Ler linha a linha | `for linha in f:` | Qualquer tamanho. O arquivo é um iterador |
| Escrever | `f.write(texto)` / `f.writelines(lista)` | Nenhum dos dois acrescenta `\n` |
| Caminhos | `Path(__file__).parent / "arquivo.txt"` | Independe do diretório atual e do sistema |
| Pastas | `mkdir(parents=True, exist_ok=True)` | Script idempotente |
| Copiar e mover | `shutil.copy`, `shutil.move` | `rmtree` apaga sem lixeira |
| Erros | `FileNotFoundError`, `PermissionError`, `UnicodeDecodeError`... | Do específico para o genérico. `IOError` = `OSError` |
| CSV | `csv.DictReader` / `DictWriter` | `newline=""`, valores sempre `str` |
| CSV do Excel BR | `delimiter=";"`, `encoding="utf-8-sig"` | O BOM causa `KeyError` na 1ª coluna |
| Testes | `tempfile.TemporaryDirectory()` / `tmp_path` | Arquivos reais numa pasta isolada |

---

## Fontes

- Leitura e escrita de arquivos, tutorial oficial (português): <https://docs.python.org/pt-br/3/tutorial/inputoutput.html#reading-and-writing-files>
- Função `open` e modos (português): <https://docs.python.org/pt-br/3/library/functions.html#open>
- `pathlib` (português): <https://docs.python.org/pt-br/3/library/pathlib.html>
- `shutil` (português): <https://docs.python.org/pt-br/3/library/shutil.html>
- Hierarquia de exceções de SO (português): <https://docs.python.org/pt-br/3/library/exceptions.html#os-exceptions>
- Módulo `csv`, incluindo a nota sobre `newline=""` (português): <https://docs.python.org/pt-br/3/library/csv.html>
- `tempfile` (português): <https://docs.python.org/pt-br/3/library/tempfile.html>
- PEP 686, UTF-8 como padrão: <https://peps.python.org/pep-0686/>
- Repositório de aulas da DIO, módulo "05 - Manipulação de arquivos": <https://github.com/digitalinnovationone/trilha-python-dio>