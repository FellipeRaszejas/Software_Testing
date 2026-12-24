"""
API de treino para o Postman (Módulo A).

Imita os formatos das provas MA1 (estilo OrangeHRM: {"data": ..., "meta": {...}})
e MA2 (estilo Hyperspace: {"code": 200, "message": "...", "data": ...}).

Como rodar (no venv do D1, que já tem FastAPI e uvicorn):
    venv\\Scripts\\python api_treino.py
Documentação interativa: http://127.0.0.1:18700/docs

Tudo fica na memória: ao reiniciar, os dados voltam ao início.
"""
import base64
import hashlib
import random
import secrets
import string
import struct
import zlib
from datetime import date, timedelta

import uvicorn
from fastapi import Body, FastAPI, File, Form, Header, HTTPException, Query, UploadFile
from fastapi.responses import JSONResponse, RedirectResponse, Response

app = FastAPI(title="API de treino - Postman (Módulo A)")

# ---------------------------------------------------------------------------
# Usuários fixos (como as contas admin, manager e employee da MA1)
# ---------------------------------------------------------------------------
USUARIOS = {
    "admin": {"password": "admin123", "empNumber": 1, "employeeId": "0001", "firstName": "Admin", "lastName": "User"},
    "manager": {"password": "manager123", "empNumber": 2, "employeeId": "0002", "firstName": "Manager", "lastName": "Boss"},
    "employee": {"password": "employee123", "empNumber": 3, "employeeId": "0003", "firstName": "Employee", "lastName": "Worker"},
}
TOKENS = {}            # token -> username
SKILLS = {}            # id -> dict
EMPLOYEES = {u["empNumber"]: {k: v for k, v in u.items() if k != "password"} for u in USUARIOS.values()}
POSTS = {}
OAUTH_CLIENTS = {}     # clientId -> dict
OAUTH_CODES = {}       # code -> {clientId, challenge}
REFRESH = {}           # refresh_token -> clientId
CODIGOS = set()        # códigos de verificação emitidos
SEQ = {"skill": 0, "emp": 3, "post": 0}


def _png(largura=200, altura=200):
    """Gera um PNG de ruído (não comprime bem, então fica grande)."""
    rnd = random.Random(42)
    linhas = b"".join(b"\x00" + bytes(rnd.getrandbits(8) for _ in range(largura * 3)) for _ in range(altura))

    def chunk(tipo, dados):
        return struct.pack(">I", len(dados)) + tipo + dados + struct.pack(">I", zlib.crc32(tipo + dados) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", largura, altura, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(linhas)) + chunk(b"IEND", b"")


AUTUMN = _png()


def _usuario(authorization):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Unauthorized")
    token = authorization.split(" ", 1)[1]
    if token not in TOKENS:
        raise HTTPException(401, "Invalid token")
    return TOKENS[token]


# ---------------------------------------------------------------------------
# Autenticação
# ---------------------------------------------------------------------------
@app.get("/api/auth/verify-code")
def verify_code():
    codigo = f"{random.randint(0, 999999):06d}"
    CODIGOS.add(codigo)
    return {"code": 200, "message": "Successful", "data": codigo}


@app.post("/api/auth/login")
def login(body: dict = Body(...)):
    nome = body.get("username")
    if nome not in USUARIOS or USUARIOS[nome]["password"] != body.get("password"):
        return JSONResponse({"code": 401, "message": "Invalid credentials", "data": None}, status_code=401)
    if body.get("verifyCode") is not None and body["verifyCode"] not in CODIGOS:
        return JSONResponse({"code": 400, "message": "Invalid verify code", "data": None}, status_code=400)
    token = secrets.token_hex(16)
    TOKENS[token] = nome
    return {"code": 200, "message": "Login successful",
            "data": {"access_token": token, "nick_name": USUARIOS[nome]["firstName"]}}


@app.post("/api/auth/logout")
def logout(authorization: str = Header(None)):
    _usuario(authorization)
    TOKENS.pop(authorization.split(" ", 1)[1], None)
    return {"code": 200, "message": "Logout successful", "data": None}


# ---------------------------------------------------------------------------
# CRUD de Habilidades (o padrão das 5 interfaces da MA1)
# ---------------------------------------------------------------------------
@app.post("/api/admin/skills")
def criar_skill(body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    SEQ["skill"] += 1
    skill = {"id": SEQ["skill"], "name": body.get("name"), "description": body.get("description")}
    SKILLS[skill["id"]] = skill
    return {"data": skill, "meta": [], "rels": []}


@app.put("/api/admin/skills/{skill_id}")
def atualizar_skill(skill_id: int, body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    if skill_id not in SKILLS:
        raise HTTPException(404, "Record Not Found")
    SKILLS[skill_id].update({k: v for k, v in body.items() if k in ("name", "description")})
    return {"data": SKILLS[skill_id], "meta": [], "rels": []}


@app.get("/api/admin/skills/{skill_id}")
def obter_skill(skill_id: int, authorization: str = Header(None)):
    _usuario(authorization)
    if skill_id not in SKILLS:
        raise HTTPException(404, "Record Not Found")
    return {"data": SKILLS[skill_id], "meta": [], "rels": []}


@app.get("/api/admin/skills")
def listar_skills(authorization: str = Header(None)):
    _usuario(authorization)
    return {"data": list(SKILLS.values()), "meta": {"total": len(SKILLS)}, "rels": []}


@app.delete("/api/admin/skills")
def excluir_skills(body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    ids = body.get("ids", [])
    for i in ids:
        SKILLS.pop(i, None)
    return {"data": ids, "meta": [], "rels": []}


# ---------------------------------------------------------------------------
# Funcionários
# ---------------------------------------------------------------------------
@app.post("/api/pim/employees")
def criar_funcionario(body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    SEQ["emp"] += 1
    emp = {"empNumber": SEQ["emp"], "employeeId": body.get("employeeId"),
           "firstName": body.get("firstName"), "lastName": body.get("lastName")}
    EMPLOYEES[emp["empNumber"]] = emp
    return {"data": emp, "meta": [], "rels": []}


@app.get("/api/pim/employees")
def listar_funcionarios(nameOrId: str = Query(None), authorization: str = Header(None)):
    _usuario(authorization)
    lista = list(EMPLOYEES.values())
    if nameOrId:
        lista = [e for e in lista if nameOrId in (e["employeeId"] or "") or nameOrId in (e["firstName"] or "")]
    return {"data": lista, "meta": {"total": len(lista)}, "rels": []}


@app.get("/api/pim/employees/{emp_number}")
def obter_funcionario(emp_number: int, authorization: str = Header(None)):
    _usuario(authorization)
    if emp_number not in EMPLOYEES:
        raise HTTPException(404, "Record Not Found")
    return {"data": EMPLOYEES[emp_number], "meta": [], "rels": []}


@app.get("/api/leave/leave-period")
def periodo_licenca(authorization: str = Header(None)):
    _usuario(authorization)
    ano = date.today().year
    return {"data": [], "meta": {"currentLeavePeriod": {"startDate": f"{ano}-01-01", "endDate": f"{ano}-12-31"}}}


# ---------------------------------------------------------------------------
# Buzz (para path params e campos aninhados)
# ---------------------------------------------------------------------------
@app.post("/api/buzz/posts")
def postar(body: dict = Body(...), authorization: str = Header(None)):
    usuario = USUARIOS[_usuario(authorization)]
    SEQ["post"] += 1
    post = {"id": SEQ["post"], "type": body.get("type"), "text": body.get("text"),
            "employee": {"empNumber": usuario["empNumber"], "employeeId": usuario["employeeId"]}, "likes": 0}
    POSTS[post["id"]] = post
    return {"data": post, "meta": [], "rels": []}


@app.post("/api/buzz/shares/{share_id}/likes")
def curtir(share_id: int, authorization: str = Header(None)):
    usuario = USUARIOS[_usuario(authorization)]
    if share_id not in POSTS:
        raise HTTPException(404, "Record Not Found")
    POSTS[share_id]["likes"] += 1
    return {"data": {"share": {"id": share_id}, "employee": {"employeeId": usuario["employeeId"]}}, "meta": [], "rels": []}


# ---------------------------------------------------------------------------
# Arquivos (header content-type e tamanho da resposta)
# ---------------------------------------------------------------------------
@app.post("/api/upload/file")
async def upload(file: UploadFile = File(...), title: str = Form(...), authorization: str = Header(None)):
    _usuario(authorization)
    conteudo = await file.read()
    if not conteudo:
        return JSONResponse({"code": 400, "message": "File cannot be empty", "data": None}, status_code=400)
    return {"code": 200, "message": "Successful",
            "data": {"title": title, "fileName": file.filename, "fileType": file.content_type,
                     "fileSize": len(conteudo), "md5": hashlib.md5(conteudo).hexdigest()}}


@app.get("/autumn.png")
def autumn():
    return Response(AUTUMN, media_type="image/png")


# ---------------------------------------------------------------------------
# Planilha de horas (datas: semana de segunda a domingo)
# ---------------------------------------------------------------------------
@app.post("/api/time/timesheets")
def criar_planilha(body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    dia = date.fromisoformat(body["date"])
    inicio = dia - timedelta(days=dia.weekday())
    return {"data": {"id": random.randint(1, 9999), "startDate": inicio.isoformat(),
                     "endDate": (inicio + timedelta(days=6)).isoformat(),
                     "status": {"id": "NOT SUBMITTED", "name": "Not Submitted"}}, "meta": [], "rels": []}


# ---------------------------------------------------------------------------
# OAuth 2.0 com PKCE (o cenário de token de acesso da MA1)
# ---------------------------------------------------------------------------
@app.post("/api/oauth/clients")
def criar_cliente(body: dict = Body(...), authorization: str = Header(None)):
    _usuario(authorization)
    client_id = secrets.token_hex(8)
    OAUTH_CLIENTS[client_id] = {"clientId": client_id, "name": body.get("name"),
                                "redirectUri": body.get("redirectUri", "http://127.0.0.1/callback"),
                                "confidential": body.get("confidential", False)}
    return {"data": OAUTH_CLIENTS[client_id], "meta": [], "rels": []}


@app.get("/api/oauth/authorize")
def autorizar(client_id: str, response_type: str, code_challenge: str,
              code_challenge_method: str, authorized: bool = True):
    if client_id not in OAUTH_CLIENTS or response_type != "code" or code_challenge_method != "S256" or not authorized:
        raise HTTPException(400, "invalid_request")
    code = secrets.token_hex(10)
    OAUTH_CODES[code] = {"clientId": client_id, "challenge": code_challenge}
    return RedirectResponse(f"{OAUTH_CLIENTS[client_id]['redirectUri']}?code={code}&state=ok", status_code=302)


@app.post("/api/oauth/token")
def token(grant_type: str = Form(...), client_id: str = Form(...), code: str = Form(None),
          code_verifier: str = Form(None), refresh_token: str = Form(None)):
    if grant_type == "authorization_code":
        dados = OAUTH_CODES.pop(code, None)
        if not dados or dados["clientId"] != client_id:
            raise HTTPException(400, "invalid_grant")
        esperado = base64.urlsafe_b64encode(hashlib.sha256(code_verifier.encode()).digest()).rstrip(b"=").decode()
        if esperado != dados["challenge"]:
            raise HTTPException(400, "invalid_grant: code_verifier")
    elif grant_type == "refresh_token":
        if REFRESH.pop(refresh_token, None) != client_id:
            raise HTTPException(400, "invalid_grant")
    else:
        raise HTTPException(400, "unsupported_grant_type")
    novo_refresh = secrets.token_hex(16)
    REFRESH[novo_refresh] = client_id
    access = secrets.token_hex(16)
    TOKENS[access] = "admin"
    return {"access_token": access, "token_type": "Bearer", "expires_in": 3600, "refresh_token": novo_refresh}


@app.get("/callback")
def callback(code: str = None):
    return {"code": code}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=18700)
