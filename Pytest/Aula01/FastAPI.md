# Aula 01: Configurando o Ambiente de Desenvolvimento

Anotações da aula 01 do curso **FastAPI do Zero** (Eduardo Mendes, *dunossauro*), **versão 4.0 do texto** (a que usa **taskipy**). Este documento cobre:

- as ferramentas instaladas e o papel de cada uma;
- cada comando de terminal, com o equivalente no Windows;
- o arquivo `pyproject.toml`, seção por seção;
- o primeiro "Hello, World!" com FastAPI e o primeiro teste com pytest;
- uma lista de verificação para confirmar que o ambiente ficou correto.

## Sumário

1. [Objetivo da aula](#1-objetivo-da-aula)
2. [Visão geral: como as ferramentas se encaixam](#2-visão-geral-como-as-ferramentas-se-encaixam)
3. [Comandos de terminal, passo a passo](#3-comandos-de-terminal-passo-a-passo)
4. [O arquivo pyproject.toml](#4-o-arquivo-pyprojecttoml)
5. [Ruff: linter e formatador](#5-ruff-linter-e-formatador)
6. [pytest e cobertura](#6-pytest-e-cobertura)
7. [Taskipy: atalhos de comandos](#7-taskipy-atalhos-de-comandos)
8. [Hello, World! com FastAPI](#8-hello-world-com-fastapi)
9. [O primeiro teste](#9-o-primeiro-teste)
10. [Versionando com Git](#10-versionando-com-git)
11. [Lista de verificação do ambiente](#11-lista-de-verificação-do-ambiente)
12. [Problemas comuns](#12-problemas-comuns)
13. [Versão 4.0 × versão atual do curso](#13-versão-40--versão-atual-do-curso)
14. [Correções das anotações originais](#14-correções-das-anotações-originais)
15. [Tabela-resumo](#15-tabela-resumo)

> Todos os comandos foram executados em Linux, com Poetry 2.4.3 e Python 3.13. Os equivalentes para Windows seguem a documentação oficial de cada ferramenta e estão marcados como **não testados** quando for o caso.

---

## 1. Objetivo da aula

| Objetivo | Resultado esperado |
|---|---|
| Configurar o ambiente de desenvolvimento | Python, pipx e Poetry instalados. Projeto com ambiente virtual próprio |
| Instalar e configurar as ferramentas de desenvolvimento | Ruff, pytest, pytest-cov e taskipy configurados no `pyproject.toml` |
| Instalar o FastAPI | `fastapi[standard]` como dependência do projeto |
| Fazer o primeiro "Hello, World!" | Servidor respondendo `{"message": "Olá Mundo!"}` em `http://127.0.0.1:8000` |
| Escrever o primeiro teste | Teste passando, com 100% de cobertura no `app.py` |
| Versionar o projeto | Repositório no GitHub com `.gitignore` e primeiro commit |

---

## 2. Visão geral: como as ferramentas se encaixam

```text
Sistema operacional
└── Python (instalado no sistema)
    └── pipx ............................ instala ferramentas globais, cada uma isolada
        └── Poetry ...................... gerencia o projeto
            ├── poetry-plugin-shell ..... adiciona o comando `poetry shell`
            ├── versões do Python ....... `poetry python install 3.13`
            └── projeto fast_zero
                └── ambiente virtual (.venv) ... dependências SÓ deste projeto
                    ├── fastapi[standard] ...... produção (vai para o servidor)
                    └── grupo dev .............. só desenvolvimento
                        ├── pytest + pytest-cov
                        ├── ruff
                        └── taskipy
```

| Conceito | Definição | Exemplo cotidiano |
|---|---|---|
| **Ambiente virtual** (*virtual environment*, venv) | Pasta com um Python e as bibliotecas de **um** projeto, separadas dos outros projetos | Cada obra tem a sua caixa de ferramentas. Trocar uma ferramenta numa obra não afeta as outras |
| **Gerenciador de pacotes** | Instala, atualiza e remove bibliotecas (`pip`) | O pedreiro que busca o material |
| **Gerenciador de projetos** | Além de instalar, cria a estrutura, o venv, registra as versões e executa comandos no ambiente certo (Poetry) | O mestre de obras que organiza tudo |
| **Dependência de produção** | Biblioteca de que a aplicação precisa para **funcionar** (FastAPI) | O cimento: vai para dentro da construção |
| **Dependência de desenvolvimento** | Biblioteca usada só para **construir e verificar** (pytest, Ruff) | O nível e a trena: usados na obra, não ficam na casa |

### 2.1 Por que tantas camadas

| Sem a camada | Problema |
|---|---|
| Sem **pipx** (instalando o Poetry com `pip install` global) | O Poetry e as suas dependências se misturam com o Python do sistema e podem quebrar outros programas |
| Sem **ambiente virtual** | Dois projetos que precisam de versões diferentes da mesma biblioteca entram em conflito |
| Sem **Poetry** | É preciso criar o venv, ativá-lo, instalar e registrar as versões à mão |
| Sem **grupo dev** | O pytest e o Ruff seriam instalados também no servidor de produção, sem necessidade |

---

## 3. Comandos de terminal, passo a passo

### 3.1 Instalando as ferramentas globais (uma vez por computador)

| # | Comando (Linux/macOS, como na aula) | Windows (PowerShell) | O que faz |
|---|---|---|---|
| 1 | `pip install --user pipx` | `py -m pip install --user pipx` | Instala o pipx para o seu usuário |
| 2 | `pipx ensurepath` | `py -m pipx ensurepath` | Coloca a pasta dos programas do pipx no `PATH`. **Feche e abra o terminal depois** |
| 3 | `pipx install poetry` | `pipx install poetry` | Instala o Poetry num ambiente isolado e deixa o comando `poetry` disponível |
| 4 | `pipx inject poetry poetry-plugin-shell` | igual | Instala o plugin que cria o comando `poetry shell` (removido do Poetry 2.0) |
| 5 | `poetry python install 3.13` | igual | O Poetry baixa e instala o Python 3.13 para usar nos projetos |

| Termo | Significado |
|---|---|
| **`PATH`** | Lista de pastas onde o sistema procura os programas digitados no terminal. Se a pasta do pipx não estiver no `PATH`, aparece "poetry não é reconhecido como comando" |
| **`--user`** | Instala só para o seu usuário, sem precisar de administrador |
| **`py`** (Windows) | Inicializador do Python no Windows, que escolhe a versão instalada |
| **`inject`** | Instala um pacote **dentro** do ambiente isolado de uma ferramenta já instalada pelo pipx |

> Os comandos da coluna Windows seguem a documentação do pipx e não foram testados aqui. Se você instalou o Python pela Microsoft Store, o comando pode ser `python` em vez de `py`.

### 3.2 Criando o projeto

| # | Comando | O que faz |
|---|---|---|
| 6 | `poetry new --flat fast_zero` | Cria a pasta `fast_zero` com `pyproject.toml`, `README.md`, o pacote `fast_zero/` e a pasta `tests/`. `--flat` coloca o pacote na raiz (o padrão do Poetry é dentro de `src/`) |
| 7 | `cd fast_zero` | Entra na pasta do projeto. **Todos os comandos seguintes são executados aqui** |
| 8 | `poetry env use 3.13` | Diz ao Poetry qual Python usar para criar o ambiente virtual do projeto |
| 9 | Editar `requires-python = ">=3.13,<4.0"` | Informa a faixa de versões do Python aceitas pelo projeto (seção 4.1: **obrigatório** para o taskipy instalar) |
| 10 | `poetry install` | Cria o ambiente virtual e instala o que estiver no `pyproject.toml` |
| 11 | `poetry add 'fastapi[standard]'` | Instala o FastAPI com os extras `standard` e registra no `pyproject.toml` |
| 12 | `poetry add --group dev pytest pytest-cov taskipy ruff` | Instala as ferramentas de desenvolvimento no grupo `dev` |

**Estrutura criada pelo `poetry new --flat`:**

```text
fast_zero/
├── fast_zero/
│   └── __init__.py      ← transforma a pasta num pacote Python importável
├── pyproject.toml       ← configuração do projeto e das ferramentas
├── README.md
└── tests/
    └── __init__.py
```

**`fastapi[standard]`:** os colchetes indicam **extras**, que são pacotes opcionais instalados junto. O `standard` traz:
- o `uvicorn` (servidor);
- o `fastapi-cli` (comando `fastapi dev`);
- o `httpx` (cliente HTTP usado pelo `TestClient`).

Por isso, o teste funciona sem instalar o `httpx` separadamente. Isso foi conferido: o teste passou só com o `fastapi[standard]`.

**Aspas no Windows:** no PowerShell, `'fastapi[standard]'` com aspas simples funciona. No Prompt de Comando (`cmd`), use aspas duplas: `"fastapi[standard]"`.

### 3.3 Executando o projeto

| Comando | O que faz |
|---|---|
| `poetry shell` | Entra no ambiente virtual do projeto (precisa do plugin do passo 4). O prompt passa a mostrar o nome do venv |
| `poetry run <comando>` | Executa **um** comando dentro do ambiente virtual, sem entrar nele |
| `fastapi dev fast_zero/app.py` | Sobe o servidor de desenvolvimento, que reinicia sozinho a cada arquivo salvo |
| `uvicorn fast_zero.app:app` | Sobe o servidor chamando o Uvicorn diretamente: `pasta.arquivo:variável` |
| `python -i fast_zero/app.py` | Executa o arquivo e abre o terminal interativo (REPL) com tudo carregado, para chamar `read_root()` à mão |
| `Ctrl+C` | Para o servidor |
| `exit` | Sai do ambiente virtual aberto pelo `poetry shell` |

| Situação | Comando |
|---|---|
| Ambiente virtual **ativo** (depois do `poetry shell`) | `task test` |
| Ambiente virtual **não ativo** | `poetry run task test` |

Fora do ambiente virtual, `task` não é encontrado, porque o taskipy foi instalado **dentro** do venv. Isso foi conferido.

**Alternativa sem plugin (Poetry 2.x):** `poetry env activate` imprime o comando de ativação do venv. No PowerShell, para executar direto: `Invoke-Expression (poetry env activate)` (documentação do Poetry, não testado aqui).

### 3.4 Tarefas do taskipy

| Comando | Executa | Quando usar |
|---|---|---|
| `task lint` | `ruff check` | Procurar problemas no código |
| `task format` | `ruff check --fix`, depois `ruff format` | Corrigir e formatar automaticamente |
| `task run` | `fastapi dev fast_zero/app.py` | Subir o servidor |
| `task test` | `ruff check`, depois `pytest ...`, depois `coverage html` | Rodar lint, testes e relatório de cobertura |

### 3.5 Git

| Comando | O que faz |
|---|---|
| `pipx run ignr -p python > .gitignore` | Baixa o `ignr` temporariamente, gera um `.gitignore` para Python e descarta o `ignr` |
| `git init .` | Cria o repositório Git local |
| `gh repo create` | Cria o repositório no GitHub (pergunta nome e visibilidade) |
| `git add .` | Adiciona as alterações ao próximo commit |
| `git commit -m "chore: configuração inicial do projeto"` | Registra um ponto na história do projeto |
| `git push` | Envia os commits para o GitHub |

`pipx install` × `pipx run`: o `install` deixa a ferramenta disponível para sempre. O `run` executa uma vez e não deixa nada instalado, ideal para ferramentas de uso único, como o `ignr`.

---

## 4. O arquivo pyproject.toml

O `pyproject.toml` é o arquivo central do projeto. Ele usa o formato **TOML**: cada `[nome]` abre uma **tabela** (seção) e, abaixo dela, vêm os pares `chave = valor`. O padrão é que cada ferramenta leia a sua configuração em `[tool.<nome-da-ferramenta>]`.

Arquivo de referência, conferido em funcionamento: [`pyproject-referencia.toml`](pyproject-referencia.toml).

### 4.1 `[project]`: dados do projeto

```toml
[project]
name = "fast-zero"
version = "0.1.0"
description = ""
authors = [{name = "Seu Nome", email = "seu@email.com"}]
readme = "README.md"
requires-python = ">=3.13,<4.0"
dependencies = [
    "fastapi[standard] (>=0.168.1,<0.169.0)"
]
```

| Chave | Significado |
|---|---|
| `name` | Nome do pacote. O Poetry atual escreve `fast-zero` (com hífen). A pasta do código continua `fast_zero` (com underline): os dois funcionam |
| `requires-python` | Faixa de versões do Python em que o projeto pode rodar |
| `dependencies` | Dependências de **produção**. Escritas pelo `poetry add` |
| `(>=0.168.1,<0.169.0)` | **Restrição de versão**: aceita atualizações de correção (`0.168.2`), mas não a próxima versão menor (`0.169`), que poderia mudar o comportamento |

⚠️ **Erro mais provável:** o `poetry new` atual gera `requires-python = ">=3.13"`, **sem** o `<4.0`. O taskipy declara que só funciona em Python `<4.0`, então o `poetry add --group dev ... taskipy ...` **falha** com `version solving failed`. Isso foi reproduzido. A aula manda ajustar essa linha logo depois do `poetry env use`. **Correção:** `requires-python = ">=3.13,<4.0"`.

### 4.2 `[dependency-groups]`: dependências de desenvolvimento

```toml
[dependency-groups]
dev = [
    "pytest (>=9.2.0,<10.0.0)",
    "pytest-cov (>=7.1.0,<8.0.0)",
    "taskipy (>=1.14.1,<2.0.0)",
    "ruff (>=0.17.7,<0.18.0)"
]
```

| Formato | Quem gera | Situação |
|---|---|---|
| `[dependency-groups]` | Poetry atual (2.2 ou mais novo, padrão PEP 735) | ✅ O que o seu Poetry deve ter gerado |
| `[tool.poetry.group.dev.dependencies]` com `pytest = "^8.4.0"` | Poetry 2.0/2.1 (mostrado na aula 4.0) | ✅ Também válido |

Os dois formatos funcionam. **Não os misture** nem copie um para dentro do outro: deixe o que o `poetry add` gerou. As versões também mudam conforme a data da instalação, o que é esperado.

### 4.3 `[tool.ruff]`, `[tool.ruff.lint]`, `[tool.ruff.format]`

```toml
[tool.ruff]
line-length = 79
extend-exclude = ['migrations']

[tool.ruff.lint]
preview = true
select = ['I', 'F', 'E', 'W', 'PL', 'PT']

[tool.ruff.format]
preview = true
quote-style = 'single'
```

Explicação na seção 5.

### 4.4 `[tool.pytest.ini_options]`

```toml
[tool.pytest.ini_options]
pythonpath = "."
addopts = '-p no:warnings'
```

Explicação na seção 6.

### 4.5 `[tool.taskipy.tasks]`

```toml
[tool.taskipy.tasks]
lint = 'ruff check'
pre_format = 'ruff check --fix'
format = 'ruff format'
run = 'fastapi dev fast_zero/app.py'
pre_test = 'task lint'
test = 'pytest -s -x --cov=fast_zero -vv'
post_test = 'coverage html'
```

Explicação na seção 7.

### 4.6 `[build-system]`

```toml
[build-system]
requires = ["poetry-core>=2.0.0,<3.0.0"]
build-backend = "poetry.core.masonry.api"
```

Diz qual ferramenta empacota o projeto. É gerado pelo `poetry new` e **não precisa ser alterado**.

### 4.7 Erros comuns no pyproject.toml

| Erro | Sintoma | Correção |
|---|---|---|
| `requires-python = ">=3.13"` sem `<4.0` | `version solving failed` ao adicionar o taskipy | `">=3.13,<4.0"` |
| Tabela repetida (dois `[tool.ruff]`) | `poetry` ou `ruff` acusam *duplicate key* / *table already defined* | Uma única tabela de cada |
| `[tool.taskipy]` em vez de `[tool.taskipy.tasks]` | `task --list` não mostra nada | O nome completo é `[tool.taskipy.tasks]` |
| `[tool.pytest]` em vez de `[tool.pytest.ini_options]` (na versão 4.0) | Configuração ignorada em versões antigas do pytest | Na 4.0, use `[tool.pytest.ini_options]` |
| Aspas "curvas" coladas de editor de texto (`“ ”`) | Erro de leitura do TOML | Use aspas retas `"` ou `'` |
| Caminho de app errado em `run` | `task run` não encontra o arquivo | `fastapi dev fast_zero/app.py`, relativo à raiz do projeto |
| Editar o `pyproject.toml` e não rodar `poetry install` | Pacote listado, mas não instalado | Depois de editar dependências à mão, rode `poetry install` |

---

## 5. Ruff: linter e formatador

O **Ruff** é uma ferramenta escrita em Rust que reúne, num só programa, as regras de várias ferramentas tradicionais da comunidade Python (projeto PyCQA). Ela tem duas funções:

| Função | Comando | O que faz | Altera o arquivo? |
|---|---|---|---|
| **Linter** (análise **estática**) | `ruff check` | **Lê** o código, sem executá-lo, e aponta violações de boas práticas e possíveis erros | Não (só com `--fix`) |
| **Formatador** | `ruff format` | Reescreve o **estilo** do código: espaços, quebras de linha, aspas | Sim |

**Análise estática:** analisar o código **sem executá-lo**, só lendo o texto. É diferente do teste, que **executa** o código para ver o comportamento.

**Exemplo cotidiano:** o linter é o revisor que lê o texto e marca os problemas. O formatador é o diagramador que ajusta margens e espaçamentos sem mudar o conteúdo.

### 5.1 Configuração global

| Chave | Valor | Significado |
|---|---|---|
| `line-length` | `79` | Tamanho máximo de linha, como sugere a PEP 8 |
| `extend-exclude` | `['migrations']` | Ignora a pasta `migrations`, que terá código gerado automaticamente pelo Alembic (aula 04) |

### 5.2 Regras do linter

| Código | Origem | O que verifica |
|---|---|---|
| `I` | isort | **Ordem dos imports**: em ordem alfabética e em grupos (biblioteca padrão, terceiros, do projeto) |
| `F` | Pyflakes | **Erros lógicos** detectáveis sem executar: import não usado, variável não definida |
| `E` | pycodestyle (erros) | **Erros de estilo** da PEP 8: linhas em branco, espaços, tamanho de linha |
| `W` | pycodestyle (avisos) | **Avisos de estilo**: espaço no fim da linha, linha em branco no fim do arquivo |
| `PL` | Pylint | **Boas práticas** e possíveis defeitos: funções com argumentos demais, comparações suspeitas |
| `PT` | flake8-pytest-style | **Boas práticas de testes com pytest** |

`preview = true` ativa regras e comportamentos ainda em fase de testes no Ruff.

### 5.3 Formatador

| Chave | Valor | Significado |
|---|---|---|
| `preview` | `true` | Usa o estilo de formatação mais recente |
| `quote-style` | `'single'` | Converte strings para aspas simples (`'texto'`). É escolha pessoal do autor do curso |

### 5.4 Na prática

```text
$ task lint
missing-blank-lines-before-top-level-definition: [*] Expected 2 blank lines, found 1
 --> fast_zero/app.py:5:1
Found 1 error.
[*] 1 fixable with `--fix`.
```

| Parte da mensagem | Significado |
|---|---|
| `missing-blank-lines-...` | Nome da regra. É a regra `E302`, que a aula mostra pelo código. O Ruff 0.17 exibe o nome |
| `fast_zero/app.py:5:1` | Arquivo, linha 5, coluna 1 |
| `[*]` | Pode ser corrigido automaticamente com `--fix` |

Depois de `task format`, a linha em branco que faltava é inserida, e o `task lint` passa a mostrar `All checks passed!`.

**Por que isso importa:** com regras automáticas, todo o código do time segue o mesmo padrão, e o código parece ter sido escrito por uma só pessoa. As revisões de código passam a discutir lógica, e não espaços e aspas.

---

## 6. pytest e cobertura

### 6.1 Ferramentas

| Ferramenta | Papel |
|---|---|
| **pytest** | Framework para **escrever e executar** testes. Encontra os arquivos `test_*.py` e as funções `test_*`, executa e mostra o resultado |
| **pytest-cov** | Plugin que mede a **cobertura**: quais linhas do código foram executadas pelos testes. Usa a biblioteca `coverage` |

### 6.2 Configuração

| Chave | Valor | Significado |
|---|---|---|
| `pythonpath` | `"."` | Adiciona a raiz do projeto aos caminhos de import. Sem isso, `from fast_zero.app import app` dentro de `tests/` pode falhar com `ModuleNotFoundError` |
| `addopts` | `'-p no:warnings'` | Opções acrescentadas a **toda** execução do pytest. `-p no:warnings` desativa o plugin de avisos, deixando a saída mais limpa |

### 6.3 Opções usadas no `task test`

| Opção | Significado |
|---|---|
| `-s` | Mostra os `print` dos testes (sem `-s`, o pytest captura e esconde a saída) |
| `-x` | Para no **primeiro** teste que falhar |
| `--cov=fast_zero` | Mede a cobertura do pacote `fast_zero` |
| `-vv` | Modo muito detalhado: mostra o nome de cada teste e diferenças completas quando um `assert` falha |

### 6.4 Lendo a cobertura

```text
Name                    Stmts   Miss  Cover
-------------------------------------------
fast_zero/__init__.py       0      0   100%
fast_zero/app.py            5      0   100%
-------------------------------------------
TOTAL                       5      0   100%
```

| Coluna | Significado |
|---|---|
| `Stmts` | *Statements*: instruções executáveis no arquivo |
| `Miss` | Instruções que **nenhum** teste executou |
| `Cover` | Percentual executado: `(Stmts - Miss) / Stmts` |

| Situação na aula | Cobertura do `app.py` | Por quê |
|---|---|---|
| Sem nenhum teste | 0% (5 de 5 não executadas) | Nada importou nem chamou o código |
| Só o `TestClient(app)` criado, sem requisição | 80% (1 não executada) | Importar o `app.py` executa as definições (`import`, `app = ...`, decorador, `def`), mas não o corpo da função |
| Com o teste completo | 100% | A requisição `GET /` executou o `return` |

O `coverage html` gera a pasta `htmlcov/`. Abra o `htmlcov/index.html` no navegador para ver, linha a linha, o que foi executado (verde) e o que não foi (vermelho).

> **Cobertura de 100% não significa ausência de defeitos.** Significa que todas as linhas foram **executadas** pelo menos uma vez. Se o teste não tivesse os `assert`, a cobertura continuaria 100%, sem verificar nada.

### 6.5 Código de saída 5

Sem nenhum teste, o pytest termina com **código de saída 5** ("nenhum teste coletado"), que o terminal trata como erro. Por isso, na aula, o `post_test` (relatório HTML) não roda até existir o primeiro teste, e o relatório precisa ser gerado à mão com `task post_test`. Isso foi conferido.

---

## 7. Taskipy: atalhos de comandos

O **taskipy** é um executor de tarefas (*task runner*). Ele dá nomes curtos a comandos longos, definidos no `pyproject.toml`, para não ser preciso lembrar de cada comando e opção.

**Exemplo cotidiano:** os atalhos de discagem rápida de um telefone: apertar "1" liga para um número longo que ninguém precisa decorar.

### 7.1 Tarefas em cadeia: `pre_` e `post_`

Uma tarefa chamada `pre_<nome>` roda **antes** de `<nome>`, e `post_<nome>` roda **depois**. Não é preciso chamá-las diretamente.

```text
task test
   │
   ├─ 1. pre_test  → task lint → ruff check
   │       └─ falhou? PARA AQUI (os testes nem rodam)
   │
   ├─ 2. test      → pytest -s -x --cov=fast_zero -vv
   │       └─ falhou ou não coletou testes? PARA AQUI
   │
   └─ 3. post_test → coverage html  (gera htmlcov/index.html)
```

Esse comportamento foi conferido: com um problema de lint no `app.py`, o `task test` parou no Ruff e o pytest não executou.

**Por que o lint vem antes dos testes:** um problema de estilo ou de import é mais barato de detectar do que um teste falhando. É o princípio de **falhar rápido** (*fail fast*): o erro mais simples aparece primeiro.

| Tarefa | Comando real | Rodada por |
|---|---|---|
| `lint` | `ruff check` | Você, ou o `pre_test` |
| `pre_format` | `ruff check --fix` | Automaticamente, antes de `format` |
| `format` | `ruff format` | Você |
| `run` | `fastapi dev fast_zero/app.py` | Você |
| `pre_test` | `task lint` | Automaticamente, antes de `test` |
| `test` | `pytest -s -x --cov=fast_zero -vv` | Você |
| `post_test` | `coverage html` | Automaticamente, depois de `test` (se passou) |

`task --list` (ou `poetry run task --list`) mostra todas as tarefas configuradas.

---

## 8. Hello, World! com FastAPI

### 8.1 Código

```python
# fast_zero/app.py
from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def read_root():
    return {'message': 'Olá Mundo!'}
```

| Linha | Significado |
|---|---|
| `from fastapi import FastAPI` | Importa a classe que representa a aplicação |
| `app = FastAPI()` | Cria a aplicação: o objeto que recebe as requisições e decide qual função responde |
| `@app.get('/')` | **Decorador**: registra a função abaixo como responsável pelo caminho `/` no método HTTP `GET` |
| `def read_root():` | Função comum de Python. Sem o decorador, poderia ser chamada normalmente (`read_root()` no REPL) |
| `return {'message': 'Olá Mundo!'}` | O dicionário é convertido automaticamente em **JSON** na resposta |

| Termo | Significado |
|---|---|
| **Endpoint** | Combinação de **caminho + método HTTP** que a API atende: aqui, `GET /` |
| **`/` (raiz, *root*)** | O caminho principal do endereço. Por isso a função se chama `read_root` |
| **`GET`** | Método HTTP para **obter** dados. Os métodos são tema da aula 02 |
| **JSON** | Formato de texto para trocar dados. Um dicionário Python vira `{"message":"Olá Mundo!"}` |

O decorador do FastAPI usa exatamente o mecanismo estudado no guia de decoradores: ele recebe a função e a registra na aplicação, sem mudar o que ela retorna.

### 8.2 Servindo a aplicação

| Peça | Papel |
|---|---|
| **FastAPI** | Define **o que** a API faz (rotas e respostas) |
| **Uvicorn** | **Servidor**: recebe as conexões de rede e repassa ao FastAPI. O FastAPI sozinho não escuta a rede |
| **`fastapi dev`** | Comando do FastAPI CLI que inicia o Uvicorn em modo de desenvolvimento, com recarga automática ao salvar |

Saída relevante do `fastapi dev`:

```text
Serving at: http://127.0.0.1:8000
API docs: http://127.0.0.1:8000/docs
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...] using WatchFiles
```

| Parte do endereço | Significado |
|---|---|
| `http://` | **Protocolo**: as regras da comunicação na web |
| `127.0.0.1` | Endereço de **loopback**: aponta para o próprio computador. Só você acessa |
| `:8000` | **Porta**: o "número da sala" reservado para a aplicação no computador |
| `/docs` | Documentação interativa gerada automaticamente pelo FastAPI |
| `reloader ... WatchFiles` | Observa os arquivos e reinicia o servidor a cada alteração salva |

Conferido: `GET /` respondeu `{"message":"Olá Mundo!"}` e `/docs` respondeu com status 200.

| Comando | Recarga automática | Uso |
|---|---|---|
| `fastapi dev fast_zero/app.py` | Sim | Desenvolvimento |
| `uvicorn fast_zero.app:app` | Não (sem `--reload`) | Chamada direta do servidor |
| `fastapi run` | Não | Produção (citado na saída do comando) |

---

## 9. O primeiro teste

### 9.1 Código

```python
# tests/test_app.py
from http import HTTPStatus

from fastapi.testclient import TestClient

from fast_zero.app import app


def test_root_deve_retornar_ok_e_ola_mundo():
    client = TestClient(app)  # Arrange

    response = client.get('/')  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {'message': 'Olá Mundo!'}  # Assert
```

| Elemento | Significado |
|---|---|
| `test_app.py` | O pytest só procura arquivos que começam com `test_` |
| `test_root_deve_...` | O nome descreve o comportamento esperado: "a raiz deve retornar OK e Olá Mundo" |
| `TestClient(app)` | **Cliente de teste**: faz requisições à aplicação **sem subir servidor**, chamando o app diretamente |
| `client.get('/')` | Faz um `GET /`, como o navegador faria |
| `HTTPStatus.OK` | Constante da biblioteca padrão que vale `200`. Mais legível do que o número solto |
| `response.json()` | Converte o corpo JSON da resposta de volta em dicionário |

**Os três grupos de imports** estão separados por linha em branco e em ordem: biblioteca padrão (`http`), terceiros (`fastapi`) e o próprio projeto (`fast_zero`). É a regra `I` do Ruff.

### 9.2 Estrutura AAA

| Fase | Linha | O que acontece |
|---|---|---|
| **Arrange** (organizar) | `client = TestClient(app)` | Prepara o necessário para o teste. Ainda não é o teste em si |
| **Act** (agir) | `response = client.get('/')` | Executa a ação sobre o **SUT** (*System Under Test*, o sistema sob teste), aqui a rota `/` |
| **Assert** (afirmar) | `assert ...` | Verifica se o resultado é o esperado. Todo teste precisa de pelo menos um `assert` |

**Exemplo cotidiano:** testar um micro-ondas. **Arrange**: colocar a xícara de água. **Act**: ligar por 1 minuto. **Assert**: verificar se a água esquentou.

### 9.3 Dois asserts, duas verificações independentes

| Assert | Detecta |
|---|---|
| `status_code == HTTPStatus.OK` | Erro na rota (404 se o caminho mudasse, 500 se a função lançasse exceção) |
| `json() == {'message': 'Olá Mundo!'}` | Conteúdo errado mesmo com a rota funcionando |

---

## 10. Versionando com Git

| Passo | Motivo |
|---|---|
| `.gitignore` **antes** do primeiro `git add` | Evita enviar o ambiente virtual (`.venv/`), caches (`__pycache__/`, `.pytest_cache/`, `.ruff_cache/`) e o relatório `htmlcov/`, que são gerados localmente |
| `poetry.lock` **deve** ir para o Git | Registra as versões exatas instaladas. Em outro computador, `poetry install` instala as mesmas versões |
| Mensagem `chore: configuração inicial do projeto` | Padrão **Conventional Commits**: o prefixo diz o tipo de mudança. `chore` = configuração e ferramentas, sem mudar o comportamento do sistema |

**Para quem usa mais de um computador:** com `pyproject.toml` e `poetry.lock` no repositório, o fluxo no outro computador é:
1. `git clone`;
2. `poetry env use 3.13`;
3. `poetry install`.

O ambiente virtual **não** é copiado, ele é recriado a partir desses dois arquivos.

| Prefixo | Uso |
|---|---|
| `feat` | Nova funcionalidade |
| `fix` | Correção de bug |
| `chore` | Configuração, dependências, ferramentas |
| `refactor` | Reorganização sem mudar o comportamento |
| `test` | Testes |
| `docs` | Documentação |

---

## 11. Lista de verificação do ambiente

Rode na pasta do projeto, no terminal. Cada linha deve dar o resultado indicado:

| # | Comando | Resultado esperado |
|---|---|---|
| 1 | `pipx --version` | Mostra a versão (o pipx está no `PATH`) |
| 2 | `poetry --version` | `Poetry (version 2.x.x)` |
| 3 | `pipx list --include-injected` | Lista o `poetry` e, em "Injected Packages", o `poetry-plugin-shell` |
| 4 | `poetry env info` | Mostra o Python 3.13 (ou o escolhido) e o caminho do venv do projeto |
| 5 | `poetry check` | `All set!`: o `pyproject.toml` é válido |
| 6 | `poetry show --only dev` | Inclui `pytest`, `pytest-cov`, `ruff` e `taskipy` (e as dependências deles, como `coverage`) |
| 7 | `poetry run task --list` | Lista as 7 tarefas |
| 8 | `poetry run task lint` | `All checks passed!` |
| 9 | `poetry run task test` | `1 passed`, cobertura 100% e `Wrote HTML report to htmlcov/index.html` |
| 10 | `poetry run task run` + abrir `http://127.0.0.1:8000` | `{"message":"Olá Mundo!"}` |
| 11 | `git status` | Não lista `.venv/`, `__pycache__/` nem `htmlcov/` (o `.gitignore` funciona) |

---

## 12. Problemas comuns

| Sintoma | Causa | Solução |
|---|---|---|
| `version solving failed` ao instalar o taskipy | `requires-python` sem `<4.0` | `requires-python = ">=3.13,<4.0"` e repetir o `poetry add` |
| `'poetry' não é reconhecido como um comando` | Pasta do pipx fora do `PATH` | `pipx ensurepath` e **reabrir** o terminal |
| `'task' não é reconhecido` | Ambiente virtual não ativo | `poetry shell` antes, ou `poetry run task ...` |
| `The command "shell" does not exist` | Plugin não instalado (Poetry 2 removeu o `shell`) | `pipx inject poetry poetry-plugin-shell` |
| No PowerShell, erro ao ativar o venv: "execução de scripts foi desabilitada" | Política de execução do Windows bloqueia scripts | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (configuração documentada pela Microsoft, não testada aqui) |
| VS Code sublinha `from fastapi import FastAPI` em vermelho, mas o código roda | O editor está usando outro Python, e não o do venv | `Ctrl+Shift+P` → "Python: Select Interpreter" → escolher o do projeto (`poetry env info --path` mostra o caminho) |
| `ModuleNotFoundError: No module named 'fast_zero'` nos testes | `pythonpath` não configurado, ou pytest rodado fora da raiz | Conferir `[tool.pytest.ini_options]` e rodar a partir da pasta do projeto |
| `task test` não gera o `htmlcov` | Nenhum teste coletado (código 5) ou um teste falhou | Escrever o teste, ou rodar `task post_test` à mão |
| `task test` nem chama o pytest | O lint (`pre_test`) encontrou problemas | `task format` e depois `task lint` |

---

## 13. Versão 4.0 × versão atual do curso

O site tem **versões numeradas** do texto. Os links `.../4.0/01/` e `.../estavel/` mostram aulas **diferentes**. As suas anotações seguem a **4.0** (taskipy).

| Item | Versão 4.0 (taskipy) | Versão atual / estável |
|---|---|---|
| Python mínimo | 3.11 | 3.13 |
| Executor de tarefas | **taskipy** (`task test`) | **Poe the Poet** (`poetry test`) |
| Instalação do executor | `poetry add --group dev taskipy` | `pipx inject poetry poethepoet[poetry_plugin]` |
| Encadeamento | `pre_test` / `post_test` | `test.sequence = [...]` |
| `poetry shell` | Usado, com plugin | Não usado: `poetry run` / comandos do Poe |
| Ferramentas dev | pytest, pytest-cov, taskipy, ruff | pytest, pytest-cov, ruff, **typos**, **httpx2** |
| Configuração do pytest | `[tool.pytest.ini_options]` | `[tool.pytest]` (pytest 9), com `--cov` e `--cov-context=test` no `addopts` |
| Venv dentro do projeto | Não citado | `poetry config virtualenvs.in-project true` (opcional) |

**Recomendação (opinião técnica):** termine o curso na **mesma versão** em que começou. Misturar as duas quebra os comandos: o `task test` da 4.0 não existe na versão atual, e o `poetry test` da atual não existe na 4.0. Como as próximas aulas da 4.0 usam o mesmo `pyproject.toml` desta, continue nos links `/4.0/`.

---

## 14. Correções das anotações originais

| Anotação | Situação | Correção |
|---|---|---|
| "Ruff: um linter... e formatador bem poderoso e rápido" | ✅ | Escrito em Rust: daí a velocidade |
| "Durante a análise **estética**" | ❌ Termo | **Análise estática**: analisar o código **sem executá-lo**. Não tem relação com aparência |
| "ordenação alfabética de imports" | ✅ | Regra `I` (isort). Também separa em grupos: padrão, terceiros, projeto |
| "procura por erros com base em boas práticas" | ✅ | Regra `F` (Pyflakes) |
| "erro de estilo" / "aviso sobre estilo" | ✅ | Regras `E` e `W` (pycodestyle) |
| "erros em relação a boas práticas" | ✅ | Regra `PL` (Pylint) |
| Faltou | Completado | Regra `PT`: boas práticas de testes com pytest |
| "Parece que uma equipe era uma só pessoa → Padronização" | ✅ | É o objetivo do formatador e do linter juntos |
| "Pytest: pra escrever os códigos" | ⚠️ Impreciso | O pytest serve para **escrever e executar testes**, e não o código da aplicação |
| "Taskpy" | Ortografia | **taskipy** |
| "para não termos que lembrar todos os comandos" | ✅ | E para encadear tarefas (`pre_` / `post_`) |
| `task run` / `task test` | ✅ | Faltaram `task lint` e `task format`. E todos exigem o venv ativo (`poetry shell`), ou `poetry run task ...` |
| "Instalar FastApi" | Ortografia | **FastAPI** |
| Objetivos | Faltaram | Primeiro teste com pytest e cobertura. Repositório no GitHub |

---

## 15. Tabela-resumo

| Ferramenta / conceito | Papel | Comando principal |
|---|---|---|
| pipx | Instala ferramentas globais isoladas | `pipx install poetry` |
| Poetry | Gerencia projeto, venv e dependências | `poetry new`, `poetry add`, `poetry install` |
| Ambiente virtual | Bibliotecas exclusivas do projeto | `poetry shell` / `poetry run` |
| `pyproject.toml` | Configuração do projeto e das ferramentas | Editar; `poetry check` |
| `requires-python` | Faixa de versões do Python | `">=3.13,<4.0"` |
| FastAPI | Framework da API | `@app.get('/')` |
| Uvicorn | Servidor que coloca a API na rede | Chamado pelo `fastapi dev` |
| Ruff | Linter (estático) + formatador | `task lint`, `task format` |
| pytest | Escreve e executa testes | `task test` |
| pytest-cov / coverage | Mede as linhas executadas pelos testes | `--cov=fast_zero`, `coverage html` |
| taskipy | Atalhos e encadeamento de comandos | `task --list` |
| TestClient | Requisições à API sem subir servidor | `client.get('/')` |
| AAA | Estrutura de um teste | Arrange, Act, Assert |
| Git + Conventional Commits | Histórico do projeto | `git commit -m "chore: ..."` |

---

## Fontes

- FastAPI do Zero, aula 01, versão 4.0: <https://fastapidozero.dunossauro.com/4.0/01/>
- FastAPI do Zero, versão estável: <https://fastapidozero.dunossauro.com/estavel/>
- Repositório do curso (tags `v4.0` a `v4.0.4` e versão atual): <https://github.com/dunossauro/fastapi-do-zero>
- Instalação do pipx, incluindo Windows: <https://pipx.pypa.io/stable/installation/>
- Poetry, gerenciamento de ambientes e `poetry env activate`: <https://python-poetry.org/docs/managing-environments/>
- Regras do Ruff: <https://docs.astral.sh/ruff/rules/>
- taskipy: <https://github.com/taskipy/taskipy>
- pytest, códigos de saída: <https://docs.pytest.org/en/stable/reference/exit-codes.html>
- PEP 735, `[dependency-groups]`: <https://peps.python.org/pep-0735/>
- Lives de Python recomendadas pela aula: [Introdução aos testes #232](https://youtu.be/-8H2Pyxnoek), [Pytest: uma introdução #167](https://youtu.be/MjQCvJmc31A), [Pytest Fixtures #168](https://youtu.be/sidi9Z_IkLU)