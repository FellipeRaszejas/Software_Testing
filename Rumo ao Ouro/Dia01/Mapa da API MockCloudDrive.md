# Mapa da API MockCloudDrive

Escolha uma rota. Os nomes em magenta dentro do código são clicáveis e levam ao trecho que eles chamam.

### Pastas

[POST Criar pasta](#folder-create)

### Arquivos

[PUT Renomear arquivo](#file-rename) [POST Excluir vários](#batch-delete) [POST Mover vários](#batch-move) [POST Salvar versão](#version-save) [GET Listar versões](#version-list) [POST Voltar versão](#version-rollback) [GET Consultar arquivos](#files-query)

### Upload e download

[POST Enviar arquivo](#upload-file) [POST Upload rápido](#upload-fast) [POST Iniciar envio em partes](#chunk-init) [POST Enviar uma parte](#chunk-upload) [GET Partes recebidas](#chunk-status) [POST Juntar as partes](#upload-merge) [GET Baixar arquivo](#download-file)

### Segurança

[DELETE Excluir arquivo](#file-delete) [GET Ver a lixeira](#recycle-list) [POST Restaurar arquivo](#recycle-restore) [POST Criar link](#share-create) [POST Abrir link](#share-verify) [PUT Definir permissão](#permission-set) [GET Testar acesso](#access-check)

### Recursos

[GET Ver cota](#storage-quota) [POST Escolher servidor](#allocate-node)

### Funções auxiliares

[POST Checar palavra sensível](#check-path) [POST Converter datas](#convert-date) [GET Gerar código](#generate-code) [POST Verificar código](#verify-code) [POST Encurtar URL](#url-encrypt) [POST Recuperar URL](#url-decrypt)

### Servidor

[GET Início](#root) [GET Está no ar?](#health)

### Sem rota

[CORE Circuit breaker](#sem-rota)

## Criar pasta

POST /api/folder/create

Cria uma pasta nova dentro de um caminho.

Na D1: caso 01

1. Pedido schema
2. Rota app/api
3. Core a regra
4. Banco models
5. Resposta schema

### O que acontece

1. O `FolderCreate` confere o formato do JSON. Sem `folder_name`, a resposta é 422 e o resto nem roda.
2. A rota chama `FileManager.create_folder`.
3. Quatro barreiras, nesta ordem: nome vazio, 255 ou mais caracteres, caractere ilegal, pasta repetida no mesmo `parent_path`.
4. Passou em todas: grava na tabela `folders` e devolve 201 com o id.
5. Se uma barreira lançou `ValueError`, a rota o transforma em 400, com a mensagem em `detail`.

### Atenção

Só `folder_name` é validado. `parent_path` aceita qualquer texto, até `a/b`. E o código recusa 255 caracteres, embora a mensagem diga `max 255`.

### Respostas reais

`{"parent_path": "/", "folder_name": "Document"}` **201** `{"success": true, "message": "Folder 'Document' created successfully", "code": 201, "file_id": 1}`

`{"parent_path": "/", "folder_name": "Document"}` **400** `{"detail": "Folder already exists"}`

`{"parent_path": "/", "folder_name": "a/b"}` **400** `{"detail": "Folder name contains illegal characters"}`

`{"parent_path": "/", "folder_name": ""}` **400** `{"detail": "Folder name cannot be empty"}`

`{"parent_path": "/", "folder_name": "x…(255 vezes)"}` **400** `{"detail": "Folder name too long (max 255 characters)"}`

`{"parent_path": "a/b", "folder_name": "Document"}` **201** `{"success": true, "message": "Folder 'Document' created successfully", "code": 201, "file_id": 2}`

`{}` **422** `{"detail": [{"type": "missing", "loc": ["body", "folder_name"], "msg": "Field required", "input": {}}]}`

### O código, na ordem do pedido

#### FolderCreate

app/schemas/request.py, linha 6

O formato que o pedido precisa ter. Fora dele, o FastAPI responde 422 antes de a rota rodar.

```
class FolderCreate(BaseModel):
    parent_path: str = Field(default="/", max_length=1000)
    # Name validation is enforced by the FileManager.create_folder guards (400 + guard message), so no schema length constraint here
    folder_name: str = Field(...)
```

#### create_folder

app/api/v1/folder.py, linha 12

A rota: recebe o pedido, chama o core e escolhe o status.

```
@router.post("/create", response_model=BaseResponse, status_code=201)
def create_folder(request: FolderCreate, db: Session = Depends(get_db)):
    """Create a folder"""
    try:
        folder, message = FileManager.create_folder(db, request.parent_path, request.folder_name)
        return BaseResponse(success=True, message=message, code=201,file_id=folder.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

#### FileManager.create_folder

app/core/file_manager.py, linha 13

As quatro barreiras e a gravação. É o código que o seu `validar.py` imitou.

```
@staticmethod
def create_folder(db: Session, parent_path: str, folder_name: str) -> Tuple[Folder, str]:
    """Create a folder"""
    # Validate name
    if not folder_name or folder_name.strip() == "":
        raise ValueError("Folder name cannot be empty")
    if len(folder_name) >= 255:
        raise ValueError("Folder name too long (max 255 characters)")
    illegal_chars = ["/", "*", "\\", ":", "?", "\"", "<", ">", "|"]
    if any(char in folder_name for char in illegal_chars):
        raise ValueError("Folder name contains illegal characters")
    # Check whether a folder with the same name already exists
    existing = db.query(Folder).filter(
        Folder.parent_path == parent_path,
        Folder.name == folder_name,
        Folder.is_deleted == False
    ).first()
    if existing:
        raise ValueError("Folder already exists")
    folder = Folder(parent_path=parent_path, name=folder_name)
    db.add(folder)
    db.commit()
    db.refresh(folder)
    return folder, f"Folder '{folder_name}' created successfully"
```

#### get_db

app/core/database.py, linha 28

Abre uma conversa com o banco (session) para o pedido e fecha no fim, mesmo com erro. O `Depends(get_db)` da rota chama esta função.

```
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

#### SessionLocal

app/core/database.py, linha 23

Fábrica de sessions do banco.

```
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

#### Folder

app/models/file.py, linha 7

Tabela `folders`.

```
class Folder(Base):
    __tablename__ = "folders"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    parent_path = Column(String(1000), default="/")
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### BaseResponse

app/schemas/response.py, linha 6

O formato da resposta. Campo que não está aqui não sai no JSON.

```
class BaseResponse(BaseModel):
    success: bool
    message: str
    code: int = 200
    file_id: Optional[int] = None
```

## O que se repete em todas as rotas

`@router.post("/create")`

Decorator que liga um método HTTP e um endereço à função logo abaixo. O `prefix` do arquivo entra antes: `/api/folder` + `/create`.

`db: Session = Depends(get_db)`

Antes de rodar a rota, o FastAPI chama `get_db` e entrega a conexão pronta. Depois da resposta, ela é fechada.

`response_model=...`

O molde da resposta. O FastAPI confere e filtra os campos por ele.

`raise ValueError` no core

O core detecta o problema e lança o erro. Ele não conhece HTTP nem status.

`raise HTTPException` na rota

A rota captura o `ValueError` e o transforma em resposta: status, mais a mensagem em `detail`.

`db.add`, `db.commit`, `db.refresh`

`add` separa para gravar, `commit` grava, `refresh` lê de volta, já com o `id` que o banco criou.

`db.query(File).filter(...).first()`

É um `SELECT` escrito em Python. `first()` traz o primeiro ou `None`; `all()` traz uma lista.

`@staticmethod` e `@classmethod`

Métodos chamados direto pela classe, sem criar objeto: `FileManager.create_folder(db, "/", nome)`. É assim que o unit test os chama.

Dois bancos diferentes

O `app\main.py` usa `app_running_cloud_drive.db`. Os testes usam outro, definido no `conftest.py`. O que você cria no Swagger não aparece nos testes.

## Os status que esta API usa

- **200** Funcionou. Aqui também aparece em falhas de negócio: lote, link, código e acesso negado. Confira sempre o corpo.
- **201** Criou algo: pasta, arquivo, versão ou link.
- **400** O core recusou: a mensagem do `ValueError` vem em `detail`.
- **403** Nome de arquivo com palavra sensível, no upload.
- **404** Arquivo não encontrado, só na rota de download.
- **422** O formato do pedido está errado. A rota nem chegou a rodar.
- **429** Pedidos demais no conversor de datas.
- **500** Erro não previsto: cai no `except Exception`.
- **503** Nenhum servidor de armazenamento disponível.

O código é o do projeto oficial da D1 de Xangai. Os exemplos são respostas reais, obtidas ao rodar a API em 19/12/2026, com Python 3.10 e um banco vazio; ids e códigos sorteados vão mudar no seu computador. O mapa de casos vem da trilha de treinamento.