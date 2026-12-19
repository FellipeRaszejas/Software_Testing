# Ambiente virtual no PyCharm

Guia de consulta rápida. Para quando o PyCharm não acha o `pytest`, usa o Python errado ou mostra `Invalid environment`.

> **Versão:** a página oficial descreve o PyCharm **2026.3**. O da prova é o **2025.2.3**, então nomes de menu podem mudar um pouco. Se não achar uma opção, abra `Ctrl+Alt+S` e pesquise `interpreter`.

## 1. O que é

| Termo | Significado |
|---|---|
| **Interpreter** | O `python.exe` que executa o código |
| **Base interpreter** | O Python instalado no Windows, usado para criar o ambiente |
| **Virtual environment (`venv`)** | Uma pasta com um Python e pacotes só daquele projeto |

Cada projeto tem seus pacotes. Assim, o `pytest` 7.3.1 da prova não briga com outra versão de outro projeto.

## 2. Qual caminho usar

| Situação | Caminho |
|---|---|
| O projeto **já tem** a pasta `venv` (caso da D1, depois do `startup_venv.bat`) | Seção 3 |
| Projeto novo, **sem** `venv` | Seção 4 |
| O projeto tem `requirements.txt` | Seção 5 |

## 3. Usar um ambiente que já existe (caso da prova)

1. Abra a **pasta** do projeto no PyCharm, não um arquivo solto.
2. `Ctrl+Alt+S` e vá até o interpretador do projeto.
3. **Add Interpreter** → **Add Local Interpreter**.
4. No tipo de ambiente, escolha **Python**.
5. Selecione o interpretador na lista. Se não aparecer, clique em `...` e aponte para:

```text
<pasta do projeto>\venv\Scripts\python.exe
```

6. Confirme com **OK**.

**Erro comum:** escolher o Python de `AppData\Local\Programs\Python\Python310`. Esse é o do sistema, e não enxerga os pacotes do `venv`.

## 4. Criar um ambiente novo

**Pelo PyCharm:**

1. `Ctrl+Alt+S` → interpretador → **Add Interpreter** → **Add Local Interpreter**.
2. No tipo de ambiente, escolha **Virtualenv**.
3. **Base interpreter:** Python 3.10.
4. **Location:** uma pasta vazia, normalmente `<projeto>\venv`.
5. **Inherit packages from base interpreter:** deixe desmarcado, para manter o projeto isolado.
6. **OK**.

**Pelo terminal (CMD):**

```bat
py -3.10 -m venv venv
venv\Scripts\activate
python -m pip install pytest==7.3.1
```

## 5. Criar a partir do `requirements.txt`

1. **File** → **Open** e abra a pasta que contém o `requirements.txt`.
2. Aceite **Create a virtual environment using requirements.txt**.
3. Confira a pasta e o interpretador base. Confirme com **OK**.

O PyCharm cria o ambiente e instala os pacotes da lista.

## 6. Conferir se deu certo

No terminal do PyCharm, com o ambiente ativado:

```bat
where python
python --version
python -m pytest --version
```

A **primeira** linha do `where python` deve terminar em `venv\Scripts\python.exe`.

## 7. Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `Invalid environment` | O `python.exe` não está nesse caminho, ou a versão não é suportada | Conferir o caminho da seção 3 |
| `No module named pytest` | O interpretador é o do sistema | Trocar para o do `venv` |
| `pytest` não é reconhecido | O `venv` não está ativado, ou não traz o `pytest.exe` | Usar `python -m pytest` |
| O `venv` parou depois de mover a pasta | O ambiente guarda caminhos absolutos | Apagar a pasta `venv` e criar de novo |
| O `venv` nasceu com outra versão | O `python` do `PATH` não era o 3.10 | Conferir `python --version` **antes** do `startup_venv.bat` |

## Origem de cada parte

- **Documentação do PyCharm:** passos das seções 3, 4 (pelo PyCharm) e 5, e o aviso `Invalid environment`.
- **Complemento da IA:** seção 1, comandos de terminal, seção 6 e o restante da seção 7.

Fonte: [PyCharm, Configure a virtualenv environment](https://www.jetbrains.com/help/pycharm/creating-virtual-environment.html), consultada em 19/12/2026.
