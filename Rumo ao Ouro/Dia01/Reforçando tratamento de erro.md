# Processo de aprendizado: Dia 01

Aqui fica o que **eu** entendi, com as minhas palavras, e onde eu ainda tenho dúvida. A IA formata, valida, corrige e pergunta exatamente onde faltou.

**Tema atual:** o caminho de um pedido na API MockCloudDrive, a partir da rota `POST /api/folder/create`.

## Sumário

1. [Como este documento funciona](#1-como-este-documento-funciona)
2. [Painel](#2-painel)
3. [Registros](#3-registros)
4. [Perguntas](#4-perguntas)
5. [Explicações aprofundadas](#5-explicações-aprofundadas)
6. [Rascunho](#6-rascunho)

---

## 1. Como este documento funciona

1. Eu escrevo no [Rascunho](#6-rascunho), do meu jeito, sem me preocupar com a forma.
2. A IA leva o texto para os [Registros](#3-registros), **sem trocar as minhas palavras**.
3. Abaixo do meu texto, ela escreve a validação, separada do que é meu.
4. O que faltou vira pergunta. Eu respondo, e o registro é atualizado.
5. Cada erro meu ganha uma [explicação aprofundada](#5-explicações-aprofundadas).

| Parte do registro | Quem escreve |
|---|---|
| **Meu entendimento** (texto com `>` na frente) | Eu |
| **Validação**, **Correção** e **Lacuna** | IA |
| **Pergunta** | IA |
| **Minha resposta** (texto com `>` na frente) | Eu |

| Situação | Significado |
|---|---|
| **Certo** | O conceito está correto |
| **Quase** | A ideia está certa, mas falta precisão |
| **Corrigir** | O conceito está errado |
| **Em aberto** | Falta a minha resposta |

---

## 2. Painel

| # | Assunto | Situação | O que falta |
|---|---|---|---|
| 1 | Para que serve o `FolderCreate` | **Certo** | Nada: a P1 separou formato de regra |
| 2 | O molde do pedido e o caminho padrão | **Quase** | Trocar arquivo por pasta e rota por caminho |
| 3 | O `try` e a escolha do `except` | **Certo** | Nada: a P5 mostrou que o tipo é o mesmo |
| 4 | Como a linha cria uma pasta | **Certo** | Nada: a P6 confirmou |
| 5 | O router e o `BaseResponse` | **Certo** | Nada: a P7 confirmou |
| 6 | `raise`, `except` e o `as e` | **Quase** | Explicar por que o `except Exception` captura um `ValueError`: P10 |
| 7 | De onde vem o `db` | **Quase** | Conexão, e não dados |
| 8 | O `strip()` cria uma cópia | **Quase** | Responder a P11 |
| 9 | O papel do `folder.py` | **Quase** | Quem valida o body é o `FolderCreate` |

---

## 3. Registros

### Registro 1: para que serve o `FolderCreate`

*19/12/2026 · `app/schemas/request.py` · caso 01 da D1*

**Meu entendimento**

> Como ele quebra sem, estou suspeitando que ele é o corpo da requisitação do postman

**Validação: quase**

- **Certo:** o `FolderCreate` está ligado ao corpo (*body*) da requisição.
- **Certo:** sem ele, quebra. Apagar a classe impede a API de ligar, com `ImportError`.

**Correção**

| Eu disse | O preciso é |
|---|---|
| Ele **é** o corpo da requisição | Ele é o **molde** do corpo (body): diz quais campos precisam vir e de que tipo |

O corpo é o texto JSON que sai do Postman. O `FolderCreate` é a classe que confere esse texto e o transforma em um objeto Python.

**Lacuna**

Duas camadas podem recusar o pedido, e o status mostra qual delas foi:

| Quem recusa | O que olha | Status |
|---|---|---|
| `FolderCreate` (schema) | O **formato**: o campo veio? É texto? | 422 |
| `FileManager.create_folder` (core) | A **regra**: o nome é permitido? | 400 |

**422, o `FolderCreate` recusou:** `folder_name` veio como número.

![Pedido com número no lugar de texto e resposta 422](prints/08_ERRADO_422_numero_no_lugar_de_texto.png)

**400, o core recusou:** o formato está certo, mas a pasta já existe.

![Pedido repetido e resposta 400](prints/11_ERRADO_400_pasta_repetida.png)

Meu texto ainda não separa essas duas. A P1 é sobre isso.

---

### Registro 2: o molde do pedido e o caminho padrão

*19/12/2026 · `app/schemas/request.py` · caso 01 da D1*

**Meu entendimento**

> Lendo o código:
>
> Existe uma parte separada somente para requisições realizadas, nele tem a de criação de um arquivo (createFolder), ele presenta que pode vir uma rota para onde deve ser baixado e caso não venha será uma generica ( / ). Como ele definiu isso?

**Validação: quase**

- **Certo:** existe uma parte só para o que chega nos pedidos: o arquivo `schemas/request.py`.
- **Certo:** o caminho pode vir ou não. Se não vier, usa `/`.

**Correção**

| Eu disse | O preciso é |
|---|---|
| Criação de um **arquivo** | Criação de uma **pasta** (*folder*). Arquivo é *file* e tem outras rotas |
| **createFolder** | São dois nomes: `FolderCreate` é a classe (o molde), e `create_folder` é a função |
| Uma **rota** para onde | Um **caminho** (`parent_path`). Rota é o endereço da API, como `/api/folder/create` |
| Deve ser **baixado** | Deve ser **criada**. Nada é baixado nesta rota |

**Resposta: como ele definiu isso?**

Com o `default`, nesta linha:

```python
parent_path: str = Field(default="/", max_length=1000)
```

O valor do `default` só entra quando o campo **não vem**. O `folder_name` usa `Field(...)`, sem valor padrão, e por isso é obrigatório.

O pedido abaixo não tem `parent_path`, e mesmo assim responde 201:

![Pedido sem parent_path e resposta 201](prints/02_CERTO_201_sem_parent_path_usa_o_padrao.png)

---

### Registro 3: o `try` e a escolha do `except`

*19/12/2026 · `app/api/v1/folder.py` · caso 01 da D1*

**Meu entendimento**

> Depois no arquivo onde tem a tratação de erros, onde try tenta fazer uma ação e se o try falhar, deve retornar essas excessões, passando uma por uma e vendo em qual especifica ela se encaixa (exemplo: é tipo de valor invalido, quantidade de caracteres,etc)

**Validação: quase**

- **Certo:** o `try` tenta, e o `except` só roda se algo falhar.
- **Certo:** os `except` são testados um por um, de cima para baixo, e só o primeiro que combina roda.

**Correção**

| Eu disse | O preciso é |
|---|---|
| O `except` separa por **motivo** (valor inválido, quantidade de caracteres) | O `except` separa por **tipo** de exception (`ValueError`, `Exception`) |
| **Retornar** as exceções | **Capturar** a exception e **lançar** outra, a `HTTPException` |

Quem separa por motivo são os `if` do core, em `core/file_manager.py`:

| `if` do core | Lança |
|---|---|
| Nome vazio | `ValueError("Folder name cannot be empty")` |
| 255 caracteres ou mais | `ValueError("Folder name too long (max 255 characters)")` |
| Caractere proibido | `ValueError("Folder name contains illegal characters")` |

Os motivos são diferentes, mas o **tipo é o mesmo**. Então todos caem no mesmo `except ValueError`.

**Lacuna**

Detectar e reagir ainda aparecem juntos no meu texto. A P5 é sobre isso.

---

### Registro 4: como essa linha cria uma pasta

*19/12/2026 · `app/api/v1/folder.py` e `app/core/file_manager.py` · caso 01 da D1*

**Minha dúvida**

> ```python
>  try:
>         # [4] Chama a regra no core. Ele devolve dois valores: a pasta e a mensagem
>         folder, message = FileManager.create_folder(db, request.parent_path, request.folder_name)
>         # [6] Sucesso: o id da pasta sai no campo file_id
>         return BaseResponse(success=True, message=message, code=201,file_id=folder.id)
> ```
>
> como essa linha consegue criar uma pasta?         folder, message = FileManager.create_folder(db, request.parent_path, request.folder_name)

**Resposta**

Ela **não cria uma pasta no Windows**. Ela grava uma **linha na tabela `folders`** do banco. O sistema só imita um drive na nuvem.

A linha faz duas coisas:

| Parte | O que faz |
|---|---|
| `FileManager.create_folder(...)` | Chama a função do core e entrega a conexão, o caminho e o nome |
| `folder, message =` | Recebe os **dois** valores que ela devolve, cada um em uma variável (*unpacking*) |

O trabalho acontece dentro da função chamada, depois das barreiras:

```python
folder = Folder(parent_path=parent_path, name=folder_name)  # monta o objeto, só na memória
db.add(folder)      # separa para gravar
db.commit()         # grava no banco: é aqui que a pasta passa a existir
db.refresh(folder)  # lê de volta, já com o id criado pelo banco
return folder, f"Folder '{folder_name}' created successfully"
```

Depois dos testes com os prints, a tabela ficou assim:

| id | name | parent_path |
|---|---|---|
| 1 | Teste_Print | / |
| 2 | Teste_Print_2 | / |

![Pedido completo e resposta 201](prints/01_CERTO_201_pedido_completo.png)

**Minha conclusão**

> ataaaa, todo esse tempo a criação da pasta acontecia no arquivo file_manager

**Validação: certo**

É isso. O `folder.py` só **chama**; quem **faz** é o `file_manager.py`:

```text
api/v1/folder.py                         core/file_manager.py
────────────────                         ────────────────────
FileManager.create_folder(...)  ──────►  confere as 4 barreiras
                                         Folder(...)   monta
                                         db.add        separa
                                         db.commit     GRAVA
folder, message  ◄─────────────────────  return folder, mensagem
```

**Precisão:** o `file_manager.py` é onde está o **código** que cria. A pasta criada fica guardada no **banco**, e não nesse arquivo. A P6 é sobre isso, e a P9 pergunta o que sobra para o `folder.py`.

---

### Registro 5: o router e o `BaseResponse`

*19/12/2026 · `app/api/v1/folder.py` e `app/schemas/response.py` · caso 01 da D1*

**Meu entendimento**

> O router recebe tipo de rota (exemplo: get, post, put, delete), o código http e o baseresponse

**Minha dúvida**

> O que é o baseresponse?

**Validação: quase**

```python
@router.post("/create", response_model=BaseResponse, status_code=201)
```

| Parte | O que é |
|---|---|
| `.post` | O método HTTP. Foi o que chamei de "tipo de rota" |
| `"/create"` | O endereço. **Faltou no meu texto.** Junta com o `prefix` e forma `/api/folder/create` |
| `response_model=BaseResponse` | O molde da resposta |
| `status_code=201` | O status de quando **dá certo** |

**Resposta: o que é o `BaseResponse`?**

É o **molde da saída**, do mesmo jeito que o `FolderCreate` é o molde da entrada:

```text
FolderCreate  →  confere o que ENTRA
BaseResponse  →  define o que SAI
```

| Campo | No print 01 |
|---|---|
| `success` | `true` |
| `message` | `Folder 'Teste_Print' created successfully` |
| `code` | `201` (só um campo do corpo, não é o status HTTP) |
| `file_id` | `1` (aqui leva o id da **pasta**) |

Ele só aparece no sucesso. No erro, a resposta é `{"detail": "..."}`, que vem da `HTTPException`. Para comparar, ver o print 01 no Registro 4 (sucesso) e o print 11 no Registro 1 (erro).

**Lacuna**

O `status_code` do decorator não explica de onde vem o 400. A P7 é sobre isso.

---

### Registro 6: `raise`, `except` e o `as e`

*19/12/2026 · `app/api/v1/folder.py` e `app/core/file_manager.py` · caso 01 da D1*

**Minha dúvida**

> o que o raise está fazendo, ele precisa ser junto com o except
>
> por que passamos except igual se passa em e igual um "for data in dados"

**Resposta 1: o `raise` precisa do `except`?**

**Não.** São duas peças separadas: o `raise` **lança**, e o `except` **captura**. Nesta rota existem dois `raise`, com papéis diferentes:

| Onde | Código | Papel |
|---|---|---|
| `core/file_manager.py` | `raise ValueError("...")` dentro de um `if` | **Detecta** o problema. Não tem `except` por perto |
| `api/v1/folder.py` | `raise HTTPException(...)` dentro do `except` | **Traduz** o erro do Python para uma resposta HTTP |

```text
core:   raise ValueError("Folder already exists")
              │  sobe até quem chamou
              ▼
rota:   except ValueError as e:
              raise HTTPException(status_code=400, detail=str(e))
              │  o FastAPI captura
              ▼
Postman: 400  {"detail": "Folder already exists"}
```

Eles aparecem juntos na rota porque ela captura um erro e lança outro.

**Resposta 2: o `as e` é igual ao `for data in dados`?**

A comparação é boa em um ponto: nos dois, uma **variável recebe um valor** que eu não criei à mão.

| | `for data in dados` | `except ValueError as e` |
|---|---|---|
| O que a variável recebe | Um item da lista | O erro que foi lançado |
| Quantas vezes roda | Uma para cada item | Uma, e só se der erro |
| Depois do bloco | A variável continua existindo | O Python apaga o `e` |

O `as` dá um nome ao erro para eu poder usá-lo. O `str(e)` pega a mensagem. O nome é livre: `as erro` funciona igual.

**Lacuna**

Falta ligar o tipo capturado ao status que sai. A P8 é sobre isso.

---

### Registro 7: de onde vem o `db`

*19/12/2026 · `app/api/v1/folder.py` e `app/core/database.py` · caso 01 da D1*

**Minha dúvida**

> isso vem do banco? db: Session = Depends(get_db)

**Validação: quase**

O `db` não são **dados** do banco. Ele é a **conexão** com o banco (*session*), usada para buscar e gravar.

| Parte | O que é |
|---|---|
| `db` | O nome da variável |
| `: Session` | O tipo dela: uma session do SQLAlchemy |
| `Depends(get_db)` | Pede ao FastAPI: chame `get_db` e me entregue o resultado |

A função fica em `core/database.py`:

```python
def get_db():
    db = SessionLocal()  # abre a conexão
    try:
        yield db         # entrega para a rota e espera ela terminar
    finally:
        db.close()       # fecha sempre, com ou sem erro
```

**Comparação:** o `db` é como o telefone já com a ligação feita. Ele não é a conversa, mas sem ele não dá para perguntar (`db.query`) nem avisar (`db.add`).

O `db` não vem do Postman. Por isso ele não aparece no body.

---

## 4. Perguntas

Responder **antes** de testar. Depois, testar e comparar.

**Em aberto agora:** P10 e P11, no fim desta seção.

| Pergunta | Resultado |
|---|---|
| P1, P2, P5, P6, P7 | **Certo** |
| P3 | **Certo** na segunda tentativa |
| P8 | **Quase** na segunda tentativa: faltou o porquê |
| P4, P9 | **Quase** |

### P1. Formato ou regra?

Enviei `{"folder_name": " "}`, com um espaço dentro das aspas. Qual é o status, e quem recusou: o `FolderCreate` ou o core? Por quê?

**Minha resposta**

> Irá retornar erro pois tem if core caso seja enviado algo em branco. ValueError que está recebendo o código 400

**Validação: certo**

Status 400, e quem recusou foi o **core**. O `if` usa `folder_name.strip() == ""`, e um espaço vira texto vazio.

**Para completar:** o `FolderCreate` deixou passar porque `" "` **é um texto**, e ele só confere o tipo. E o `ValueError` não carrega o 400: quem escolhe o 400 é o `except` da rota.

### P2. A ordem das barreiras

No `create_folder` do core, qual mensagem aparece se `folder_name` for `"/" * 255`? Por quê?

**Minha resposta**

> Folder name too long (max 255 characters) pois aparece primeiro, apesar de barra também ser algo invalido, ele irá travar no começo

**Validação: certo**

O `if` do tamanho vem antes do `if` dos caracteres. O primeiro `raise` interrompe a função, e o resto nem roda.

**Para os testes:** a entrada `"/" * 255` prova a ordem das barreiras, porque quebra duas regras ao mesmo tempo.

### P3. `raise` e `return`

O que a função `sacar(100, 500)`, com `raise`, mostra na tela? Por quê?

**Minha resposta**

> ela retorna o traceback e o programa para. Traga um exemplo de traceback

**Validação: certo, na segunda tentativa**

Um detalhe de palavra: a função não **retorna** o traceback. Quem mostra é o Python, porque ninguém capturou o erro. O exemplo que você pediu, lido linha por linha, está em [O que é um traceback](#51-o-que-é-um-traceback-p3).

O código da pergunta é este:

```python
def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("Saldo insuficiente")
    return saldo - valor


sacar(100, 500)
print("fim")
```

O que aparece:

```text
Traceback (most recent call last):
  ...
    raise ValueError("Saldo insuficiente")
ValueError: Saldo insuficiente
```

| | `return` | `raise` sem `except` |
|---|---|---|
| Aparece na tela? | Não, só com `print` | **Sim**, o *traceback* |
| O programa continua? | Sim | **Não.** O `"fim"` nunca aparece |

O "nada" vale para o `return`: em `sacar(100, 30)`, só o `"fim"` aparece. A P10 retoma isso.

### P4. O que o `strip()` muda

O que `validar_nome_pasta("  Document  ")` devolve: com ou sem os espaços? Por quê?

**Minha resposta**

> remove todo espaços nas laterias. exemplo: "    carros "

**Validação: quase**

- **Certo:** o `strip()` tira os espaços das laterais.
- **Faltou:** a pergunta é o que a **função** devolve. Ela devolve **com** os espaços: `"  Document  "`.

O `strip()` cria uma **cópia** limpa e não muda o original:

```python
if nome.strip() == "":   # usa a cópia só para comparar
    raise ValueError("Folder name cannot be empty")

return nome              # devolve o original, com os espaços
```

Para mudar de verdade, seria preciso guardar: `nome = nome.strip()`. A P11 retoma isso.

### P5. Motivos diferentes, mesmo `except`?

Envio uma pasta com nome `""` e outra com nome `"a/b"`. Os dois caem no mesmo `except` ou em `except` diferentes? O que muda na resposta?

Depois de responder, comparar com o [print 09](prints/09_ERRADO_400_nome_vazio.png) e o [print 10](prints/10_ERRADO_400_caractere_proibido.png).

**Minha resposta**

> Pois o tipo de invalidação é igual. Exemplo: avançar sinal vermelho e andar acima de 150 na cidade. São leis diferentes mas invalida a mesma coisa: ocorrer acidentes com pedestres

**Validação: certo**

Os dois caem no mesmo `except ValueError`, porque o tipo é igual. A comparação funciona bem:

| No trânsito | No código |
|---|---|
| Leis diferentes | `if` diferentes no core |
| O mesmo tipo de punição: multa | O mesmo tipo de exception: `ValueError` |
| O motivo escrito na multa | A mensagem em `detail` |

**Para completar:** o que muda na resposta é só o `detail`. O status é 400 nos dois.

### P6. Onde a pasta existe

A `Teste_Print` foi criada pela API. Se eu desligar e ligar a API de novo, ela ainda existe? Por quê?

**Minha resposta**

> Teste print que eu pedi? se sim ele mantem, se não ainda não vi

**Validação: certo, mas faltou o porquê**

Sim, é a pasta criada para os prints, e ela continua existindo. Ela foi gravada com `db.commit()` em um **arquivo** do disco, `app/auto_created_database/app_running_cloud_drive.db`. Desligar a API não apaga arquivos.

**Contraste:** as partes de um upload (`chunk`) ficam só na **memória**. Essas somem quando a API desliga.

### P7. O 201 e o 400

O decorator diz `status_code=201`, mas `"a/b"` responde 400. Qual linha decidiu o 400, e por que o 201 não foi usado?

**Minha resposta**

> ```python
>   except ValueError as e:
>         raise HTTPException(status_code=400, detail=str(e))
> ```
>
> Pois caiu na excessão

**Validação: certo**

A linha exata é o `raise HTTPException(status_code=400, ...)`.

**Para completar:** o `raise` do core pulou o resto do `try`. O `return BaseResponse(...)` nem rodou, e o 201 só vale quando a função chega até ele.

### P8. Sem o `except ValueError`

Se eu apagar o bloco `except ValueError` da rota e deixar só o `except Exception`, qual status `"a/b"` vai responder? Por quê?

**Minha resposta**

> responde ao 500

**Validação: quase, na segunda tentativa**

O status está certo. Faltou o **porquê**: o `except Exception` captura o `ValueError`. A explicação completa está em [Por que o `except Exception` captura um `ValueError`](#52-por-que-o-except-exception-captura-um-valueerror-p8). Testado:

```text
500  {"detail": "Folder name contains illegal characters"}
```

O `ValueError` é um **tipo de** `Exception`, como um cachorro é um tipo de animal. Quem captura `Exception` captura também o `ValueError`:

```text
Exception
├── ValueError
├── TypeError
└── ...
```

| Blocos na rota | `"a/b"` responde |
|---|---|
| `except ValueError` e `except Exception` | 400: "você enviou errado" |
| Só `except Exception` | 500: "o servidor falhou" |

A mensagem é a mesma, mas o status passa a culpar o servidor por um erro de quem enviou. É por isso que o `except ValueError` existe, e vem **primeiro**.

### P9. Para que serve o `folder.py`?

Se a criação acontece no `file_manager.py`, o que o `folder.py` faz que o `file_manager.py` não faz? O que eu perderia se ele não existisse?

**Minha resposta**

> Validação que chegou uma requisição no body

**Validação: quase**

- **Certo:** é o `folder.py` que recebe a requisição.
- **Corrigir:** quem **valida** o body é o `FolderCreate`. O `folder.py` só diz qual molde usar.

| O que o `folder.py` faz | Onde |
|---|---|
| Dá um endereço e um método à função | `@router.post("/create")` |
| Diz qual molde confere o body | `request: FolderCreate` |
| Pede a conexão com o banco | `Depends(get_db)` |
| Chama quem faz o trabalho | `FileManager.create_folder(...)` |
| Traduz o erro para HTTP | `except` e `HTTPException` |
| Monta a resposta | `BaseResponse(...)` |

Sem ele, o `create_folder` continuaria funcionando para quem chamasse pelo Python, mas o Postman **não teria como chegar** até ele. O `folder.py` é o garçom: leva o pedido e traz a resposta. O `file_manager.py` é a cozinha.

### P10. Quais letras aparecem?

```python
def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("Saldo insuficiente")
    return saldo - valor


try:
    sacar(100, 500)
    print("A")
except Exception as erro:
    print("B", erro)

print("C")
```

Quais letras aparecem na tela, e em que ordem? Por que as outras não aparecem?

**Minha resposta**

> 

### P11. Duas pastas quase iguais

Crio a pasta `"  Document  "`, com espaços. Depois crio `"Document"`, sem espaços, no mesmo caminho. A segunda é aceita ou responde `Folder already exists`? Por quê?

**Minha resposta**

> 

---

## 5. Explicações aprofundadas

Uma explicação para cada pergunta que errei na primeira tentativa.

### 5.1 O que é um traceback (P3)

**Traceback** é o relatório que o Python mostra quando um erro acontece e **ninguém captura**. Ele responde a três coisas: qual foi o erro, em que linha, e por quais funções o programa passou até chegar lá.

Vem de *trace back*, "rastrear de volta".

#### Um exemplo completo

```python
def converter_preco(texto):
    return float(texto)


def calcular_total(precos):
    total = 0
    for preco in precos:
        total = total + converter_preco(preco)
    return total


print("Abrindo a loja")
print(calcular_total(["10.5", "abc", "3"]))
print("Fechando a loja")
```

O que aparece na tela (executado de verdade):

```text
Abrindo a loja
Traceback (most recent call last):
  File "loja.py", line 13, in <module>
    print(calcular_total(["10.5", "abc", "3"]))
  File "loja.py", line 8, in calcular_total
    total = total + converter_preco(preco)
  File "loja.py", line 2, in converter_preco
    return float(texto)
ValueError: could not convert string to float: 'abc'
```

#### Como ler: de baixo para cima

| Ordem de leitura | Trecho | O que diz |
|---|---|---|
| 1º | `ValueError: could not convert...` | **O que** deu errado: o tipo e a mensagem |
| 2º | `line 2, in converter_preco` | **Onde** o erro nasceu |
| 3º | `line 8, in calcular_total` | Quem chamou `converter_preco` |
| 4º | `line 13, in <module>` | Quem chamou `calcular_total` |

`<module>` é o código fora de qualquer função. `most recent call last` avisa a ordem: a chamada **mais recente fica por último**.

#### O que acontece por dentro

Quando uma função chama outra, o Python guarda de onde ela saiu, para saber voltar. Essa pilha de chamadas se chama **call stack**.

```text
<module>  chama  calcular_total  chama  converter_preco
                                              |
                                        erro nasce aqui
   ^                  ^                       |
   |                  |                       |
ninguém captura <- ninguém captura <----------+
   |
programa para e o traceback aparece
```

1. O erro nasce em `converter_preco`. A função é interrompida ali.
2. Ela tem um `except` para esse erro? Não. O erro **sobe** para quem chamou.
3. `calcular_total` tem? Não. Sobe de novo.
4. O `<module>` tem? Não. Não há mais para onde subir.
5. O Python mostra o traceback e encerra. Por isso `Fechando a loja` não aparece.

É como um problema no trabalho: quem não sabe resolver passa para o chefe. Se chega ao topo sem solução, tudo para, e o traceback é o registro de por quem ele passou.

#### Onde ele aparece na API

Na API, o traceback fica no **terminal do servidor**, e não no Postman. Testei uma cópia da rota sem nenhum `except`, enviando `"a/b"`:

| Lugar | O que aparece |
|---|---|
| Postman | `500` e o texto `Internal Server Error` |
| Terminal da API | O traceback, terminando em `ValueError: Folder name contains illegal characters` |
| Próximo pedido | Responde normal, `201`. A API **não** parou |

A API continua porque o servidor protege cada pedido separadamente. Um script comum não tem essa proteção.

**Para quem testa:** diante de um 500, copie a última linha do traceback e a última linha `File` que seja do projeto. É o que o desenvolvedor precisa no relato do bug.

### 5.2 Por que o `except Exception` captura um `ValueError` (P8)

#### Os erros formam uma família

Cada tipo de erro em Python é uma **class**, e umas nascem de outras:

```text
Exception               "qualquer erro comum"
├── ValueError          tipo certo, valor ruim:   float("abc")
├── TypeError           tipo errado:              "a" + 1
├── LookupError
│   └── KeyError        chave que não existe:     {}["x"]
└── ...
```

Um `ValueError` **é** uma `Exception`, assim como um cachorro é um animal. O contrário não vale: nem todo animal é cachorro.

```python
issubclass(ValueError, Exception)   # True
issubclass(Exception, ValueError)   # False
```

#### Como o Python escolhe o `except`

Ele lê os blocos **de cima para baixo** e faz uma pergunta em cada um: "esse erro é deste tipo, ou filho dele?". Entra no **primeiro** "sim" e ignora os outros.

| Erro | Com `except ValueError` e depois `except Exception` | Só com `except Exception` |
|---|---|---|
| `ValueError` | Entra no `except ValueError` | Entra no `except Exception` |
| `TypeError` | Entra no `except Exception` | Entra no `except Exception` |
| `KeyError` | Entra no `except Exception` | Entra no `except Exception` |

#### O caminho do `"a/b"` sem o `except ValueError`

1. O core encontra a barra e faz `raise ValueError("Folder name contains illegal characters")`.
2. O erro sobe para a rota `create_folder`.
3. O único bloco é o `except Exception`. `ValueError` é filho de `Exception`? Sim, então entra.
4. Esse bloco responde `status_code=500`.

Ou seja, o erro **foi capturado**. Por isso não há quebra: há uma resposta pronta, com o status errado.

#### Por que isso importa

| Status | Mensagem para quem chamou |
|---|---|
| 400 | "Você enviou algo inválido. Corrija e tente de novo." |
| 500 | "O servidor falhou. Não há o que corrigir no seu pedido." |

Nome com barra é erro de quem enviou, então 500 seria um **bug da API**, mesmo com a mensagem certa. É por isso que um teste confere o **status e a mensagem**, e não só um deles.

**A ordem também conta:** com o `except Exception` em primeiro lugar, ele pegaria tudo, e o `except ValueError` nunca seria usado. O mais específico vem antes.

---

## 6. Rascunho

Escrevo aqui do meu jeito: o que entendi, o que suspeito e o que não entendi. Quando terminar, aviso a IA.

**O que entendi:**


**O que estou em dúvida:**

