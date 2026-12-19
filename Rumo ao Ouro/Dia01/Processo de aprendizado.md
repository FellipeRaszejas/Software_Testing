# Processo de aprendizado: renomear arquivo

**Tema atual:** a rota `PUT /api/file/rename`, que troca o nome de um **arquivo**. A criação de pasta e o tratamento de erro ficaram em [Reforçando tratamento de erro](Refor%C3%A7ando%20tratamento%20de%20erro.md).

## Sumário

1. [Painel](#1-painel)
2. [Registros](#2-registros)
3. [Perguntas](#3-perguntas)
4. [Explicações aprofundadas](#4-explicações-aprofundadas)
5. [Rascunho](#5-rascunho)

O texto com `>` na frente é **meu**. A validação abaixo dele é da IA. Todos os resultados foram testados na API.

---

## 1. Painel

| # | Assunto | Situação | O que falta |
|---|---|---|---|
| 1 | O que a rota precisa receber | **Certo** | Nada |
| 2 | A busca filtrada no banco | **Certo** | Nada |
| 3 | As proibições | **Quase** | Nome vazio para no `FileRename`, não no core |
| 4 | De onde vêm os parâmetros | **Quase** | Só o `new_name` vem do body |
| 5 | Camadas MVC | **Corrigir** | Trocar os papéis: [explicação 4.1](#41-as-camadas-mvc-nesta-api) |
| 6 | O corte do nome com `rsplit` | **Quase** | O corte só acontece quando o nome já existe |

---

## 2. Registros

### Registro 1. O que a rota precisa receber

**Meu entendimento**

> Agora temos a funcionalidade de renomear o arquivo (distinto de nome de pasta), não utilizamos mais o folder. Já sabemos algumas coisas, teremos de mandar o id que está salvo esse arquivo na hora de passar na rota e precisamos das informações no body do postman onde vai enviado essas informações
>
> Começa recusando se o body vier vazio.

**Validação: certo**

São dois lugares diferentes no Postman:

| Informação | Onde vai | Exemplo |
|---|---|---|
| `file_id` | Na URL, aba **Params** | `/api/file/rename?file_id=1` |
| `new_name` | No **Body**, raw, JSON | `{"new_name": "raszejas.png"}` |

Quem recusa o body vazio é o molde `FileRename`, com **422**, antes de o core rodar.

### Registro 2. A busca no banco

**Meu entendimento**

> aqui puxa o arquivo de forma filtrada do db:
>
> ```python
> file = db.query(File).filter(File.id == file_id, File.is_deleted == False).first()
> ```

**Validação: certo**

| Parte | O que faz |
|---|---|
| `db.query(File)` | Procura na tabela `files` |
| `File.id == file_id` | Só a linha com esse id |
| `File.is_deleted == False` | Só se não estiver na lixeira |
| `.first()` | Devolve a primeira linha encontrada, ou `None` se não houver |

Esse `None` é o que faz o `if not file` funcionar.

### Registro 3. As proibições

**Meu entendimento**

> proibições
>
> se não tiver arquivo (buscou algo que não tem no banco ou excluido):
>
> ```python
> if not file:
>     raise ValueError("File not found")
> ```
>
> arquivo não encontrado
>
> nome vazio ou com espaços:
>
> ```python
> if not new_name or new_name.strip() == "":
>     raise ValueError("File name cannot be empty")
> ```
>
> caracteres invalidos:
>
> ```python
> illegal_chars = ["/", "*", "\\", ":", "?", "\"", "<", ">", "|", "@"]
> if any(char in new_name for char in illegal_chars):
>     raise ValueError("File name contains illegal characters")
> ```

Explicação completa do `any`: [Função any em Python](Funcao%20any%20em%20Python.md).

**Validação: quase**

- **Certo:** arquivo inexistente ou excluído, e caracteres proibidos.
- **Precisão:** não é nome "com espaços", é nome **só** com espaços. `minha foto.png` é aceito.
- **Faltou:** o nome vazio nem chega ao core. O `FileRename` tem `min_length=1` e recusa antes.

| `new_name` | Status | Quem recusou |
|---|---|---|
| `""` | 422 | `FileRename` |
| `" "` | 400, `File name cannot be empty` | Core |
| `"a/b.png"` | 400, `File name contains illegal characters` | Core |
| `"a.png"`, com `file_id=99` | 400, `File not found` | Core |

Isso é diferente da criação de pasta: lá, `""` passava pelo `FolderCreate` e dava 400.

### Registro 4. Os parâmetros

**Meu entendimento**

> Aqui ela recebe de parametros (dentro do body) seu novo nome
>
> ```python
> def rename_file(db: Session, file_id: int, new_name: str) -> Tuple[File, str]:
> ```

**Validação: quase**

O `new_name` vem do body, sim. Mas são **três** parâmetros, cada um de um lugar:

| Parâmetro | De onde vem |
|---|---|
| `db` | Do `Depends(get_db)`: é a conexão |
| `file_id` | Da URL |
| `new_name` | Do body, por `request.new_name` |

O `-> Tuple[File, str]` é o que a função **devolve**: o arquivo e a mensagem. Por isso a rota recebe dois valores: `file, message = FileManager.rename_file(...)`.

### Registro 5. As camadas

**Meu entendimento**

> Se fosse separar em camadas MVC
>
> Model -> models/file.py - > É o que fica gravado. O Request só confere o que entra
>
> View -> O JSON da resposta -> Não precisava ser necessariamente dentro do código
>
> Controller -> api/v1/file.py -> É quem recebe o pedido e chama o core


**Validação: corrigir**

| Camada | Você escreveu | Nesta API |
|---|---|---|
| Model | Request | `models/file.py` |
| View | file | A resposta JSON: `FileRenameResponse` |
| Controller | file_manager | A rota: `api/v1/file.py` |

O `file_manager.py` é uma camada a mais, de **regras**. O motivo de cada troca está na [explicação 4.1](#41-as-camadas-mvc-nesta-api).

### Registro 6. O corte do nome

**Meu entendimento**

> Aqui tive dúvida, está cortando o código para quando dizer a alteração não mexer no formato do arquivo?
>
> ```python
> if existing:
>     # Automatically append suffix
>     # [4] Corta no último ponto: "foto.final.png" vira ["foto.final", "png"]
>     name_parts = new_name.rsplit(".", 1)
>     # [4] Com extensão: o (1) entra antes do ponto
>     if len(name_parts) == 2:
>         new_name = f"{name_parts[0]} (1).{name_parts[1]}"
>     # [4] Sem extensão: o (1) vai no fim
>     else:
>         new_name = f"{new_name} (1)"
> ```
>
> Exemplo: raszejas.png
>
> remove o .png para alterar a informação e dai concatena para se tornar um só

**Validação: quase**

**Certo:** ele separa o `png`, altera o nome e junta tudo de novo.

**Faltou a condição.** Isso só roda dentro do `if existing`, quando **outro arquivo já tem esse nome**. O objetivo é pôr o `(1)` no lugar certo:

| Passo | Valor |
|---|---|
| Nome pedido, que já existe | `"raszejas.png"` |
| `rsplit(".", 1)` | `["raszejas", "png"]` |
| Junta com o `(1)` | `"raszejas (1).png"` |
| Sem o corte, ficaria | `"raszejas.png (1)"`: o Windows não reconheceria o formato |

**A API não protege o formato.** Sem nome repetido, ela grava exatamente o que você mandou:

| Arquivo | `new_name` | Resultado |
|---|---|---|
| `raszejas.png` | `foto` | `foto`, sem extensão |
| `raszejas.png` | `foto.txt` | `foto.txt` |

O `r` de `rsplit` é de *right*: corta a partir da direita. O `1` é o número máximo de cortes. Assim, `foto.final.png` vira `["foto.final", "png"]`.

---

## 3. Perguntas

Responder **antes** de testar.

### P1. O terceiro arquivo

Já existem `raszejas.png` e `raszejas (1).png`. Renomeio um terceiro arquivo para `raszejas.png`. Com que nome ele fica? Leia o código do Registro 6 linha por linha.

**Minha resposta**

> 

### P2. Até onde o `any` vai?

Com `new_name = "a@b?.png"` e a lista `illegal_chars` do Registro 3, qual caractere faz o `any` parar? Quantos ele testou até ali?

**Minha resposta**

> 

### P3. Onde entra a regra nova?

O cliente pede: "o nome não pode começar com ponto". Em qual arquivo você colocaria essa regra, e por que não na rota?

**Minha resposta**

> 

---

## 4. Explicações aprofundadas

### 4.1 As camadas MVC nesta API

MVC divide um sistema em três responsabilidades. Para achar a camada de um arquivo, pergunte **o que ele faz**, e não como ele se chama.

| Camada | Pergunta que ela responde | Nesta API |
|---|---|---|
| **Model** | Como os dados são e onde ficam? | `models/file.py`: a class `File`, ligada à tabela `files` |
| **View** | O que o usuário recebe de volta? | O JSON da resposta, no formato de `FileRenameResponse` |
| **Controller** | Quem recebe o pedido e decide quem chamar? | `api/v1/file.py`: a função com `@router.put` |

#### Por que o Request não é o Model

`FileRename` e `File` parecem iguais porque os dois são class com campos, mas têm trabalhos diferentes:

| | `FileRename` (schema) | `File` (model) |
|---|---|---|
| O que descreve | O que pode **entrar** no pedido | O que fica **gravado** |
| Campos | Só `new_name` | `id`, `name`, `path`, `size`, `is_deleted` e outros |
| Quanto dura | Só durante o pedido | Fica no banco |
| Ferramenta | Pydantic | SQLAlchemy |

#### Por que o file não é a View

Há **dois** arquivos chamados `file.py`, o que confunde:

| Arquivo | Papel |
|---|---|
| `models/file.py` | Model: a tabela |
| `api/v1/file.py` | Controller: a rota |

Nenhum é a View. Em um site, a View seria a tela em HTML. Esta API não tem tela, então quem faz esse papel é o **JSON** que o Postman mostra.

#### Por que o file_manager não é o Controller

O Controller **recebe e encaminha**. O `file_manager.py` não sabe o que é URL, JSON nem status 400: ele só conhece as regras. Essa camada costuma se chamar **service**, e aqui a pasta se chama `core`.

Não é exigência do MVC. É uma separação a mais, muito comum, para as regras poderem ser testadas sem ligar a API.

#### O caminho completo do renomear

```text
Postman
  |  PUT /api/file/rename?file_id=1   {"new_name": "raszejas.png"}
  v
FileRename           schema       o formato está certo?        não -> 422
  v
api/v1/file.py       CONTROLLER   chama o core
  v
file_manager.py      service      as regras permitem?          não -> ValueError -> 400
  v
models/file.py       MODEL        a linha na tabela files
  v
FileRenameResponse   VIEW         o JSON que volta, com 200
```

#### Comparando com um restaurante

| Restaurante | API |
|---|---|
| Garçom: recebe o pedido e leva à cozinha | Controller |
| Cozinheiro: sabe as receitas | Service |
| Estoque: onde os ingredientes ficam | Model |
| Prato servido | View |
| Comanda: o formato em que o pedido é anotado | Schema |

**Para os testes:** um unit test chama o `file_manager` direto e espera um `ValueError`. Um teste de API passa pelo Controller e espera o status 400. A regra é a mesma, mas o que se confere muda.

---

## 5. Rascunho

Escrevo aqui do meu jeito. Quando terminar, aviso a IA.

**O que entendi:**


**O que estou em dúvida:**

