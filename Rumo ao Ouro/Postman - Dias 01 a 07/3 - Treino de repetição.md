# Treino de repetição: Postman (dias 01 a 07)

> Três partes:
> - **A. Blocos para copiar:** para decorar a sintaxe escrevendo, como o `Treino de escrita` de Python.
> - **B. Exercícios na API de treino:** enunciados no estilo da prova, com solução escondida e autocorreção.
> - **C. Desafio final:** um mini Módulo A cronometrado.
>
> Antes, suba a API: `1 - Guia do que fazer.md`, seção 5. A sintaxe explicada está em `2 - Conteúdo - sintaxe do Postman.md`.
> 📘 Todas as soluções da parte B foram rodadas no Newman 6.2.1: **42 asserções, 0 falhas**.

---

## A. Blocos para copiar

**Como fazer:** cubra a coluna da direita. Leia a frase, escreva o código **de cabeça** no Postman (aba Tests ou Pre-request de uma requisição qualquer) e só depois compare. Errou um caractere? Escreva de novo, três vezes. 💡 Fale a frase em voz alta enquanto escreve: é ela que vai estar no enunciado.

### A1. Testes (aba Tests)

| # | Frase | Código |
|---|---|---|
| 1 | Status é 200 | `pm.test("Status code is 200", () => pm.response.to.have.status(200));` |
| 2 | Guardar o JSON | `const res = pm.response.json();` |
| 3 | name da resposta = "abc" | `pm.test("name é abc", () => pm.expect(res.data.name).to.eql("abc"));` |
| 4 | total > 0 | `pm.test("total > 0", () => pm.expect(res.meta.total).to.be.above(0));` |
| 5 | data é array | `pm.test("data é array", () => pm.expect(res.data).to.be.an("array"));` |
| 6 | clientId existe | `pm.test("clientId existe", () => pm.expect(res.data).to.have.property("clientId"));` |
| 7 | token não é nulo | `pm.test("token não é nulo", () => pm.expect(res.data.access_token).to.not.be.null);` |
| 8 | header Location presente | `pm.test("Location presente", () => pm.response.to.have.header("Location"));` |
| 9 | content-type é png | `pm.expect(pm.response.headers.get("Content-Type")).to.include("image/png");` |
| 10 | tamanho > 2.000.000 | `pm.expect(pm.response.responseSize).to.be.above(2000000);` |
| 11 | data tem 6 dígitos | `pm.expect(String(res.data)).to.match(/^\d{6}$/);` |
| 12 | message é "Successful" | `pm.expect(res.message).to.eql("Successful");` |
| 13 | campo aninhado | `pm.expect(res.data.terminationReason.name).to.eql("Aposentado");` |

### A2. Ler a requisição

| # | Frase | Código |
|---|---|---|
| 14 | Corpo da requisição como objeto | `const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));` |
| 15 | Comparar resposta com requisição | `pm.expect(res.data.name).to.eql(req.name);` |
| 16 | id do caminho | `const caminho = pm.request.url.path;` + `const idDoPath = pm.variables.replaceIn(pm.request.url.variables.get("id") \|\| caminho[caminho.length - 1]);` |
| 17 | Comparar com o id do caminho | `pm.expect(res.data.id).to.eql(Number(idDoPath));` |
| 18 | Campo de texto do form-data | `pm.request.body.formdata.get("title")` |
| 19 | Parâmetro de query | `pm.request.url.query.get("nameOrId")` |

### A3. Variáveis

| # | Frase | Código |
|---|---|---|
| 20 | Salvar id na coleção | `pm.collectionVariables.set("skillId", res.data.id);` |
| 21 | Ler da coleção | `pm.collectionVariables.get("skillId")` |
| 22 | Salvar no ambiente | `pm.environment.set("ACCESS_TOKEN", res.data.access_token);` |
| 23 | Coletar todos os ids | `pm.collectionVariables.set("allIds", JSON.stringify(res.data.map(i => i.id)));` |
| 24 | Usar no corpo | `{ "ids": {{allIds}} }` (sem aspas no `{{ }}`) |
| 25 | Apagar | `pm.collectionVariables.unset("skillId");` |

### A4. Gerar dados

| # | Frase | Código |
|---|---|---|
| 26 | Timestamp em segundos | `Math.floor(Date.now() / 1000)` |
| 27 | E-mail da MA2 | `"auto_" + Math.floor(Date.now() / 1000) + "@test.com"` |
| 28 | Um caractere de uma lista | `chars.charAt(Math.floor(Math.random() * chars.length))` |
| 29 | Uma letra minúscula | `String.fromCharCode(97 + Math.floor(Math.random() * 26))` |
| 30 | Hoje | `require("moment")().format("YYYY-MM-DD")` |
| 31 | Daqui a 90 dias | `moment().add(90, "days").format("YYYY-MM-DD")` |
| 32 | Segunda e domingo da semana | `moment(d).isoWeekday(1)` / `moment(d).isoWeekday(7)` |
| 33 | Diferença em dias | `moment(fim).diff(moment(inicio), "days")` |

### A5. Chamar outra interface

```javascript
// 34. Escreva este molde 5 vezes, até sair sem olhar
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/auth/login",
    method: "POST",
    header: { "Content-Type": "application/json" },
    body: { mode: "raw", raw: JSON.stringify({ username: "admin", password: "admin123" }) }
}, function (err, res) {
    pm.environment.set("ACCESS_TOKEN", res.json().data.access_token);
});
```

```javascript
// 35. Achar um item na lista e guardar um campo dele
const funcionario = res.json().data.find(e => e.employeeId === "0002");
pm.collectionVariables.set("empNumber0002", funcionario.empNumber);
```

```javascript
// 36. PKCE: escreva 3 vezes
const cryptojs = require("crypto-js");
const challenge = cryptojs.SHA256(verifier).toString(cryptojs.enc.Base64)
    .replace(/=+$/, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
```

---

## B. Exercícios na API de treino

**Preparação (uma vez):**

1. Crie o **ambiente** `Module_A_Treino` com `baseUrl` = `http://127.0.0.1:18700` e `ACCESS_TOKEN` vazio. Selecione-o no canto superior direito.
2. Crie a **coleção** `Module_A_Treino` com as pastas `Teste de Interface` e `Teste de cenário`.
3. Na aba **Authorization** da coleção: `Bearer Token`, valor `{{ACCESS_TOKEN}}`.

Cada exercício diz o dia do roteiro, o enunciado no formato da prova e a **autocorreção**: o que o Newman ou o Postman deve mostrar. Tente primeiro; abra a solução só depois.

---

### E1. Login no script da coleção · Dia 01

**Enunciado:** fazer login com a conta de administrador no **Script pré-requisição da coleção** e salvar o `access_token` na variável de **ambiente** `ACCESS_TOKEN`.

**Autocorreção:** depois de enviar qualquer requisição, o ambiente mostra o `ACCESS_TOKEN` preenchido. No console do Postman (**View → Show Postman Console**), aparece um `POST /api/auth/login` antes de cada requisição.

<details>
<summary>Solução</summary>

Coleção → aba **Pre-request Script** (no Postman 12: **Scripts → Pre-request**):

```javascript
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/auth/login",
    method: "POST",
    header: { "Content-Type": "application/json" },
    body: { mode: "raw", raw: JSON.stringify({ username: "admin", password: "admin123" }) }
}, function (err, res) {
    pm.environment.set("ACCESS_TOKEN", res.json().data.access_token);
});
```

</details>

---

### E2. `01_Criar uma Habilidade` · Dia 01

Pasta `Teste de Interface/Habilidades`. `POST {{baseUrl}}/api/admin/skills`, corpo `{"name": ..., "description": ...}`.

**Descrição:** o `name` é `"skill_"` + 6 caracteres aleatórios, gerado na pré-requisição e salvo na variável de coleção `skillName`.
**Asserções:** 1. O código de status da resposta é 200. 2. O name do Corpo da resposta é igual ao name do Corpo da requisição.
**Depois:** salvar o `id` criado na variável de coleção `skillId`.

**Autocorreção:** 2 testes verdes. Rodando 3 vezes, o name muda a cada vez.

<details>
<summary>Solução</summary>

Corpo (raw, JSON):

```json
{
    "name": "{{skillName}}",
    "description": "criada no treino"
}
```

Pre-request:

```javascript
const nome = "skill_" + Math.random().toString(36).substring(2, 8);
pm.collectionVariables.set("skillName", nome);
```

`Math.random().toString(36)` escreve o número na base 36 (0-9 e a-z), ex.: `"0.k3j9x2a..."`. O `substring(2, 8)` pula o `"0."` e pega 6 caracteres.

Tests:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O name do Corpo da resposta é igual ao name do Corpo da requisição", () => {
    const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
    pm.expect(pm.response.json().data.name).to.eql(req.name);
});
pm.collectionVariables.set("skillId", pm.response.json().data.id);
```

</details>

---

### E3. `02_Atualizar uma Habilidade` · Dia 01

`PUT {{baseUrl}}/api/admin/skills/{{skillId}}`.

**Descrição:** atualizar os dados criados. Novo name: `{{skillName}}_v2`.
**Asserções:** 1. Status 200. 2. O name da resposta é igual ao name da requisição.

**Autocorreção:** o name da resposta termina em `_v2`.

<details>
<summary>Solução</summary>

Corpo: `{ "name": "{{skillName}}_v2" }`

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O name do Corpo da resposta é igual ao name do Corpo da requisição", () => {
    const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
    pm.expect(pm.response.json().data.name).to.eql(req.name);
});
```

É o **mesmo** teste do E2. 💡 Na prova, esse par de testes se repete em quase todo submódulo: copie e cole.

</details>

---

### E4. `03_Obter uma Habilidade` · Dia 02

`GET {{baseUrl}}/api/admin/skills/:id`, com a Path Variable `id` = `{{skillId}}`.

**Asserções:** 1. Status 200. 2. O id da resposta é igual ao id dos **Parâmetros de Caminho** da requisição.

**Autocorreção:** rode também no **Newman**. ⚠️ Se você usou só `pm.request.url.variables.get("id")`, no Postman pode passar e no Newman dar `expected 5 to deeply equal NaN`.

<details>
<summary>Solução</summary>

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O id do Corpo da resposta é igual ao id dos Parâmetros de Caminho", () => {
    const caminho = pm.request.url.path;
    const idDoPath = pm.variables.replaceIn(pm.request.url.variables.get("id") || caminho[caminho.length - 1]);
    pm.expect(pm.response.json().data.id).to.eql(Number(idDoPath));
});
```

</details>

---

### E5. `04_Listar Todas as Habilidades` · Dia 02

`GET {{baseUrl}}/api/admin/skills`.

**Asserções:** 1. Status 200. 2. O total do Corpo da resposta é > 0. 3. Os dados são do tipo array.
**Descrição:** coletar todos os ids da resposta e armazenar na variável de coleção `allSkillIds` (igual ao `allJobTitleIds` da MA1).

**Autocorreção:** na aba **Variables** da coleção, `allSkillIds` aparece como `[1,2,...]`.

<details>
<summary>Solução</summary>

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O total do Corpo da resposta é > 0", () => {
    pm.expect(pm.response.json().meta.total).to.be.above(0);
});
pm.test("Os dados do Corpo da resposta são do tipo array", () => {
    pm.expect(pm.response.json().data).to.be.an("array");
});
const ids = pm.response.json().data.map(item => item.id);
pm.collectionVariables.set("allSkillIds", JSON.stringify(ids));
```

</details>

---

### E6. `05_Excluir Habilidades` · Dia 02

`DELETE {{baseUrl}}/api/admin/skills`, corpo `{"ids": [...]}`.

**Descrição:** `ids`: variável de coleção `allSkillIds`.
**Asserções:** 1. Status 200. 2. Os dados do Corpo da resposta são iguais aos ids do Corpo da requisição.

**Autocorreção:** depois, o `04_Listar` mostra `total` 0 e o teste "total > 0" **falha**. Está certo: confirma que a exclusão funcionou. Rode de novo do `01` ao `05` em sequência (**Run collection** na pasta) e tudo fica verde.

<details>
<summary>Solução</summary>

Corpo:

```json
{
    "ids": {{allSkillIds}}
}
```

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("Os dados do Corpo da resposta são iguais aos ids do Corpo da requisição", () => {
    const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
    pm.expect(pm.response.json().data).to.eql(req.ids);
});
```

`to.eql` compara os dois arrays **item a item**. Com `to.equal`, falharia.

</details>

---

### E7. Funcionário: criar e obter · Dia 03

Pasta `Teste de Interface/Funcionário`.

**`01_Criar um Funcionário`:** `POST /api/pim/employees`, corpo com `firstName`, `lastName` e `employeeId`. O `employeeId` são os 6 últimos dígitos de `Date.now()`, gerado na pré-requisição.
Asserções: status 200; o employeeId da resposta é igual ao da requisição. Salvar o `empNumber` na coleção.

**`02_Obter um Funcionário`:** `GET /api/pim/employees/{{empNumber}}`.
Asserções: status 200; o empNumber da resposta é igual ao empNumber do funcionário criado.

<details>
<summary>Solução</summary>

Pre-request do 01:

```javascript
pm.collectionVariables.set("novoEmployeeId", String(Date.now()).slice(-6));
```

Tests do 01:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O employeeId da resposta é igual ao da requisição", () => {
    const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
    pm.expect(pm.response.json().data.employeeId).to.eql(req.employeeId);
});
pm.collectionVariables.set("empNumber", pm.response.json().data.empNumber);
```

Tests do 02:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O empNumber é igual ao do funcionário criado", () => {
    pm.expect(pm.response.json().data.empNumber).to.eql(Number(pm.collectionVariables.get("empNumber")));
});
```

</details>

---

### E8. Imagem: header e tamanho · Dia 03

`GET {{baseUrl}}/autumn.png`, com **No Auth**.

**Asserções:** 1. O content-type do Cabeçalho da resposta é `image/png`. 2. O tamanho da imagem retornada é maior que 10000 bytes.

<details>
<summary>Solução</summary>

```javascript
pm.test("O content-type do Cabeçalho da resposta é image/png", () => {
    pm.expect(pm.response.headers.get("Content-Type")).to.include("image/png");
});
pm.test("O tamanho da imagem retornada é maior que 10000 bytes", () => {
    pm.expect(pm.response.responseSize).to.be.above(10000);
});
```

</details>

---

### E9. Imagem → Base64 e MD5 · Dia 03

Na mesma requisição do E8: converter a imagem para Base64 e salvar no ambiente `BASE64_IMG`; calcular o MD5 e salvar em `BASE64_IMG_MD5` (MA2 2.3).

**Autocorreção:** `BASE64_IMG_MD5` = **`008e862738c8bf6213e554b6e56aa376`**. A imagem da API é gerada com semente fixa, então o MD5 é sempre esse.

<details>
<summary>Solução</summary>

```javascript
const cryptojs = require("crypto-js");
const base64 = pm.response.stream.toString("base64");
pm.environment.set("BASE64_IMG", base64);
const md5 = cryptojs.MD5(cryptojs.enc.Base64.parse(base64)).toString();
pm.environment.set("BASE64_IMG_MD5", md5);
```

Se deu outro valor, você provavelmente calculou o MD5 do **texto** Base64. Ele tem de ser o dos bytes: `cryptojs.enc.Base64.parse(...)`.

</details>

---

### E10. Geradores · Dia 03

Numa requisição qualquer, na pré-requisição: gere e salve (1) `NEW_EMAIL` = `auto_{timestamp}@test.com` no **ambiente**, com o timestamp em segundos; (2) `apelido` = 8 letras minúsculas na **coleção**; (3) `folderName` = `"F_"` + 8 letras minúsculas na **coleção**.
No Tests, confira os três com regex.

<details>
<summary>Solução</summary>

Pre-request:

```javascript
pm.environment.set("NEW_EMAIL", "auto_" + Math.floor(Date.now() / 1000) + "@test.com");
let letras = "";
for (let i = 0; i < 8; i++) {
    letras += String.fromCharCode(97 + Math.floor(Math.random() * 26));
}
pm.collectionVariables.set("apelido", letras);
pm.collectionVariables.set("folderName", "F_" + letras);
```

Tests:

```javascript
pm.test("e-mail no formato auto_{timestamp}@test.com", () => {
    pm.expect(pm.environment.get("NEW_EMAIL")).to.match(/^auto_\d{10}@test\.com$/);
});
pm.test("apelido com 8 minúsculas", () => {
    pm.expect(pm.collectionVariables.get("apelido")).to.match(/^[a-z]{8}$/);
});
pm.test("folderName F_ + 8 minúsculas", () => {
    pm.expect(pm.collectionVariables.get("folderName")).to.match(/^F_[a-z]{8}$/);
});
```

Na regex, `\.` é o ponto de verdade. Sem a barra, o `.` aceita qualquer caractere.

</details>

---

### E11. Upload com form-data · Dia 04

Salve a imagem de `http://127.0.0.1:18700/autumn.png` pelo navegador. `POST {{baseUrl}}/api/upload/file`, **form-data**: `title` (Text) = `Cargo de treino` e `file` (File) = a imagem.

**Asserções:** 1. Status 200. 2. O title da resposta é igual ao da requisição. 3. O fileName da resposta é igual ao nome do arquivo enviado. 4. O fileType é `image/png` e o fileSize é maior que 10000.

<details>
<summary>Solução</summary>

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
const res = pm.response.json().data;
const form = pm.request.body.formdata;
pm.test("O title da resposta é igual ao da requisição", () => {
    pm.expect(res.title).to.eql(form.get("title"));
});
pm.test("O fileName da resposta é igual ao do arquivo enviado", () => {
    const enviado = form.find(campo => campo.key === "file").src;
    const nome = enviado.split(/[\\/]/).pop();
    pm.expect(res.fileName).to.eql(nome);
});
pm.test("fileType é image/png e fileSize > 10000", () => {
    pm.expect(res.fileType).to.eql("image/png");
    pm.expect(res.fileSize).to.be.above(10000);
});
```

</details>

---

### N1. Relatório no Newman · Dia 04

1. Exporte a coleção (**Collection v2.1**) como `Module_A_Treino.postman_collection.json` e o ambiente como `Module_A_Treino.postman_environment.json`, na mesma pasta da `autumn.png`.
2. No CMD, nessa pasta:

```bat
newman run Module_A_Treino.postman_collection.json -e Module_A_Treino.postman_environment.json --working-dir . -r cli,html --reporter-html-export Module_A_Treino_TestReport.html
```

**Autocorreção:** a coluna `failed` com **0** em todas as linhas e o arquivo `Module_A_Treino_TestReport.html` criado. Abra-o no navegador e ache o nome de cada teste.

⚠️ Se o `05_Excluir` rodar e o `04_Listar` vier **depois** dele, o "total > 0" falha. Confira a **ordem** das requisições na pasta.

---

### E12. Pré-requisição que busca um funcionário · Dia 05

Pasta `Teste de cenário/Cenários de Licença`. Requisição `GET {{baseUrl}}/api/leave/leave-period`.

**Descrição (como na MA1):** `empNumber`: o Script pré-requisição chama a interface **Listar Todos os Funcionários** para consultar o funcionário com `employeeId = 0002` e usa o `empNumber` da resposta (salve na coleção como `empNumber0002`). `fromDate` e `toDate`: use `currentLeavePeriod.startDate` e `endDate` da resposta (salve na coleção).
**Asserções:** 1. O `empNumber0002` é 2. 2. As datas estão no formato `AAAA-MM-DD`.

<details>
<summary>Solução</summary>

Pre-request:

```javascript
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/pim/employees",
    method: "GET",
    header: { Authorization: "Bearer " + pm.environment.get("ACCESS_TOKEN") }
}, function (err, res) {
    const funcionario = res.json().data.find(e => e.employeeId === "0002");
    pm.collectionVariables.set("empNumber0002", funcionario.empNumber);
});
```

Tests:

```javascript
pm.test("O empNumber do funcionário 0002 é 2", () => {
    pm.expect(Number(pm.collectionVariables.get("empNumber0002"))).to.eql(2);
});
const periodo = pm.response.json().meta.currentLeavePeriod;
pm.collectionVariables.set("fromDate", periodo.startDate);
pm.collectionVariables.set("toDate", periodo.endDate);
pm.test("Datas no formato AAAA-MM-DD", () => {
    pm.expect(periodo.startDate).to.match(/^\d{4}-\d{2}-\d{2}$/);
});
```

</details>

---

### E13. Assert chamando outra interface · Dia 05

`POST {{baseUrl}}/api/admin/skills` com `name` = 6 caracteres `a-z0-9` aleatórios (pré-requisição, variável `nome6`).

**Asserções:** 1. O name tem 6 caracteres `a-z0-9`. 2. **Chame a interface Obter uma Habilidade** com o id criado e verifique se o name é igual ao da criação.

**Autocorreção:** 2 testes verdes. No Newman, aparece um `GET /api/admin/skills/N` **depois** do POST.

<details>
<summary>Solução</summary>

Pre-request:

```javascript
const chars = "abcdefghijklmnopqrstuvwxyz0123456789";
let nome = "";
for (let i = 0; i < 6; i++) {
    nome += chars.charAt(Math.floor(Math.random() * chars.length));
}
pm.collectionVariables.set("nome6", nome);
```

Tests:

```javascript
const criado = pm.response.json().data;
pm.test("O name tem 6 caracteres a-z0-9", () => {
    pm.expect(criado.name).to.match(/^[a-z0-9]{6}$/);
});
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/admin/skills/" + criado.id,
    method: "GET",
    header: { Authorization: "Bearer " + pm.environment.get("ACCESS_TOKEN") }
}, function (err, res) {
    pm.test("Obter uma Habilidade devolve o mesmo name", () => {
        pm.expect(res.json().data.name).to.eql(criado.name);
    });
});
```

O `pm.test` está **dentro** do callback. Fora, ele rodaria antes da resposta do GET.

</details>

---

### E14. Código de verificação e login · Dia 05

Pasta `Teste de cenário/Cenário de Login`. `POST {{baseUrl}}/api/auth/login`, **No Auth**, corpo `{"username": "admin", "password": "admin123", "verifyCode": "{{VERIFY_CODE}}"}`.

**Descrição (como na MA2 1.3):** obter o código de verificação na pré-requisição (`GET /api/auth/verify-code`) e salvar no ambiente `VERIFY_CODE`.
**Asserções:** 1. O **código do Corpo** da resposta é 200. 2. A mensagem é `"Login successful"`. 3. O access_token não é nulo.

**Autocorreção:** com um código inventado (`"000000"`), a API responde 400 `Invalid verify code`. Teste os dois casos.

<details>
<summary>Solução</summary>

Pre-request:

```javascript
pm.sendRequest(pm.environment.get("baseUrl") + "/api/auth/verify-code", function (err, res) {
    pm.environment.set("VERIFY_CODE", res.json().data);
});
```

Tests:

```javascript
pm.test("O código do Corpo da resposta é 200", () => {
    pm.expect(pm.response.json().code).to.eql(200);
});
pm.test("A mensagem do Corpo da resposta é Login successful", () => {
    pm.expect(pm.response.json().message).to.eql("Login successful");
});
pm.test("O access_token do Corpo da resposta não é nulo", () => {
    pm.expect(pm.response.json().data.access_token).to.not.be.null;
});
```

</details>

---

### E15. Trocar de usuário · Dia 06

Pasta `Teste de cenário/Cenários Buzz`. `POST {{baseUrl}}/api/buzz/posts`, corpo `{"type": "text", "text": "oi"}`.

**Descrição:** use o token da conta de **gerente** (`manager` / `manager123`), obtido na pré-requisição e salvo no ambiente `MANAGER_TOKEN`.
**Asserção:** o `employee.employeeId` da resposta é `"0002"`.

<details>
<summary>Solução</summary>

Na aba Authorization **desta** requisição: `Bearer Token` com `{{MANAGER_TOKEN}}` (não herda da coleção).

Pre-request:

```javascript
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/auth/login",
    method: "POST",
    header: { "Content-Type": "application/json" },
    body: { mode: "raw", raw: JSON.stringify({ username: "manager", password: "manager123" }) }
}, function (err, res) {
    pm.environment.set("MANAGER_TOKEN", res.json().data.access_token);
});
```

Tests:

```javascript
pm.test("O employeeId do Corpo da resposta é 0002", () => {
    pm.expect(pm.response.json().data.employee.employeeId).to.eql("0002");
});
```

</details>

---

### E16. Postar e curtir: path e campo aninhado · Dia 06

Na pasta `Cenários Buzz`, em sequência:

1. **`Postar Texto`** (token do admin): asserções status 200 e `data.employee.employeeId` = `"0001"`. Salvar o `id` como `shareId`.
2. **`Curtir uma Postagem`**: `POST {{baseUrl}}/api/buzz/shares/:shareId/likes`, Path Variable `shareId` = `{{shareId}}`. Asserções: status 200 e o `share.id` da resposta é igual ao id dos Parâmetros de Caminho.

<details>
<summary>Solução</summary>

Tests do Postar:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O employeeId do Corpo da resposta é 0001", () => {
    pm.expect(pm.response.json().data.employee.employeeId).to.eql("0001");
});
pm.collectionVariables.set("shareId", pm.response.json().data.id);
```

Tests do Curtir:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O share.id do Corpo da resposta é igual ao id dos Parâmetros de Caminho", () => {
    const caminho = pm.request.url.path;
    const idDoPath = pm.variables.replaceIn(pm.request.url.variables.get("shareId") || caminho[caminho.length - 2]);
    pm.expect(pm.response.json().data.share.id).to.eql(Number(idDoPath));
});
```

`caminho.length - 2`: o caminho é `[..., "shares", "3", "likes"]`, e o id é o **penúltimo** pedaço.

</details>

---

### E17. Datas · Dia 06

Pasta `Cenários de Planilha`. `POST {{baseUrl}}/api/time/timesheets`, corpo `{"date": "{{dataPlanilha}}"}`, com `dataPlanilha` = hoje (pré-requisição).

**Asserções:** 1. Calcule a semana (segunda a domingo) a partir da data do corpo e valide `startDate` e `endDate`. 2. `status.id` = `"NOT SUBMITTED"`. 3. Bônus: calcule a data de "o 90º dia a partir de hoje" e confira que a diferença para hoje é 90.

**Autocorreção:** troque `dataPlanilha` à mão para `"2026-12-27"` (um domingo). A semana tem de ser `2026-12-21` a `2026-12-27`.

<details>
<summary>Solução</summary>

Pre-request:

```javascript
const moment = require("moment");
pm.collectionVariables.set("dataPlanilha", moment().format("YYYY-MM-DD"));
```

Tests:

```javascript
const moment = require("moment");
const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
const segunda = moment(req.date).isoWeekday(1).format("YYYY-MM-DD");
const domingo = moment(req.date).isoWeekday(7).format("YYYY-MM-DD");
pm.test("startDate e endDate da semana de segunda a domingo", () => {
    const data = pm.response.json().data;
    pm.expect(data.startDate).to.eql(segunda);
    pm.expect(data.endDate).to.eql(domingo);
});
pm.test("O status.id é NOT SUBMITTED", () => {
    pm.expect(pm.response.json().data.status.id).to.eql("NOT SUBMITTED");
});
pm.test("O 90º dia a partir de hoje", () => {
    const d90 = moment().add(90, "days").format("YYYY-MM-DD");
    pm.expect(moment(d90).diff(moment().startOf("day"), "days")).to.eql(90);
});
```

`moment().startOf("day")` é hoje à meia-noite. Sem ele, a hora atual entra na conta.

</details>

---

### E18. Cenário de token de acesso com PKCE · Dia 06

Pasta `Teste de cenário/Cenário de Obtenção de token de acesso`, **só** estas 4 requisições, nesta ordem:

1. **`Criar um Cliente OAuth`**: `POST /api/oauth/clients` (token do admin), corpo `{"name": "cli_treino", "redirectUri": "{{baseUrl}}/callback", "confidential": false}`. Asserções: status 200; o `clientId` existe. Salvar `clientId`.
2. **`Fornecer Consentimento`**: `GET /api/oauth/authorize` com os parâmetros `client_id`, `response_type=code`, `code_challenge`, `code_challenge_method=S256` e `authorized=true`. **No Auth.** Pré-requisição: gerar o `code_verifier` (64 caracteres permitidos), salvar em `CODE_VERIFIER` na **coleção** e calcular o `code_challenge`. **Desligue "Automatically follow redirects"** (aba Settings). Asserções: status **302**; header `Location` presente. Extrair o `code` do `Location`.
3. **`Obter um Token de Acesso`**: `POST /api/oauth/token`, **x-www-form-urlencoded**: `grant_type=authorization_code`, `code`, `client_id`, `code_verifier={{CODE_VERIFIER}}`. No Auth. Asserções: status 200; `access_token` existe. Salvar o `refresh_token`.
4. **`Atualizar um Token de Acesso`**: o mesmo endpoint, com `grant_type=refresh_token`, `refresh_token` e `client_id`. Asserções: status 200; `refresh_token` existe.

**Autocorreção:** se o challenge estiver errado, o passo 3 dá **400** `invalid_grant: code_verifier`: a API recalcula o hash e compara. Se esquecer de desligar o redirecionamento, o passo 2 dá **200** em vez de 302.

<details>
<summary>Solução</summary>

Tests do 1:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O clientId do Corpo da resposta existe", () => {
    pm.expect(pm.response.json().data).to.have.property("clientId");
});
pm.collectionVariables.set("clientId", pm.response.json().data.clientId);
```

Params do 2: `client_id` = `{{clientId}}`, `code_challenge` = `{{codeChallenge}}`.

Pre-request do 2:

```javascript
const permitidos = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~";
let verifier = "";
for (let i = 0; i < 64; i++) {
    verifier += permitidos.charAt(Math.floor(Math.random() * permitidos.length));
}
pm.collectionVariables.set("CODE_VERIFIER", verifier);
const cryptojs = require("crypto-js");
const challenge = cryptojs.SHA256(verifier).toString(cryptojs.enc.Base64)
    .replace(/=+$/, "")
    .replace(/\+/g, "-")
    .replace(/\//g, "_");
pm.collectionVariables.set("codeChallenge", challenge);
```

Tests do 2:

```javascript
pm.test("Status code is 302", () => pm.response.to.have.status(302));
pm.test("O cabeçalho da resposta Location está presente", () => {
    pm.response.to.have.header("Location");
});
const location = pm.response.headers.get("Location");
const code = location.split("code=")[1].split("&")[0];
pm.collectionVariables.set("authCode", code);
```

Corpo do 3 (x-www-form-urlencoded): `grant_type` = `authorization_code`, `code` = `{{authCode}}`, `client_id` = `{{clientId}}`, `code_verifier` = `{{CODE_VERIFIER}}`.

Tests do 3:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O access_token do Corpo da resposta existe", () => {
    pm.expect(pm.response.json().access_token).to.exist;
});
pm.collectionVariables.set("refreshToken", pm.response.json().refresh_token);
```

Corpo do 4: `grant_type` = `refresh_token`, `refresh_token` = `{{refreshToken}}`, `client_id` = `{{clientId}}`.

Tests do 4:

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));
pm.test("O refresh_token do Corpo da resposta existe", () => {
    pm.expect(pm.response.json().refresh_token).to.be.a("string").and.not.empty;
});
```

</details>

---

## C. Desafio final · Dia 07

⏱️ **30 minutos, sem abrir as soluções.**

1. Crie uma coleção **nova**, `Module_A1_01`, com a estrutura da prova: `Teste de Interface/Habilidades` (as 5 interfaces, nomes `01_` a `05_`) e `Teste de cenário/Cenário de Obtenção de token de acesso` (as 4 do E18, nesta ordem).
2. Login no script da coleção, token herdado pela Authorization da coleção, No Auth onde o cenário pede.
3. Salve um **exemplo** em cada requisição.
4. Exporte e rode no Newman, gerando `Module_A1_01_TestReport.html`.

**Pronto quando:** `failed` 0 em todas as linhas do Newman, nomes e ordem exatos, e o relatório na pasta. Anote o tempo que levou: é a sua marca para bater na próxima semana.
