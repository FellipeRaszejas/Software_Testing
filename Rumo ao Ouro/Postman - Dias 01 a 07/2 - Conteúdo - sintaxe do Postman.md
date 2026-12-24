# Conteúdo: a sintaxe do Postman que a prova pede

> Você já sabe a lógica de JavaScript. Este arquivo é o **dicionário**: cada frase que a prova usa, ao lado do código que a resolve.
> **Todo código daqui foi executado no Newman 6.2.1**, a versão da prova, contra a API de treino (`1 - Guia do que fazer.md`, seção 5).
> Base anterior: `Dia02/Postman/JavaScript no Postman.md` (onde ficam as abas, o primeiro `pm.test` e como ler uma falha).

Marcas: 📘 fato · 💡 recomendação · 💬 opinião técnica · ⚠️ pegadinha. Comentários `// [n]`: o mesmo número liga as linhas do mesmo assunto.

## Sumário

1. [Quando cada script roda](#1-quando-cada-script-roda)
2. [O molde de todo teste](#2-o-molde-de-todo-teste)
3. [Ler a resposta](#3-ler-a-resposta)
4. [Ler a requisição](#4-ler-a-requisição)
5. [pm.expect: frase da prova → código](#5-pmexpect-frase-da-prova--código)
6. [Variáveis](#6-variáveis)
7. [Dados aleatórios](#7-dados-aleatórios)
8. [Arrays: achar, coletar, conferir](#8-arrays-achar-coletar-conferir)
9. [pm.sendRequest: chamar outra interface](#9-pmsendrequest-chamar-outra-interface)
10. [Datas com moment](#10-datas-com-moment)
11. [Criptografia: Base64, MD5, SHA256 e PKCE](#11-criptografia-base64-md5-sha256-e-pkce)
12. [Arquivos: imagem e upload](#12-arquivos-imagem-e-upload)
13. [Newman](#13-newman)
14. [Os erros que eu cometi testando](#14-os-erros-que-eu-cometi-testando)
15. [Fontes](#15-fontes)

---

## 1. Quando cada script roda

📘 Scripts existem em três níveis: **coleção**, **pasta** e **requisição**. Para cada requisição enviada, a ordem é:

```text
Pre-request da COLEÇÃO → Pre-request da PASTA → Pre-request da REQUISIÇÃO
                         ↓
                  a requisição é enviada
                         ↓
Tests da COLEÇÃO → Tests da PASTA → Tests da REQUISIÇÃO
```

⚠️ **Um script de pasta roda antes de CADA requisição da pasta, e não uma vez só.** Na MA2, "fazer login no script pré-requisição da pasta" significa logar antes de cada requisição daquela pasta. Na saída do Newman, aparece um `POST .../login` antes de cada requisição.

| Onde escrever | Para quê, na prova |
|---|---|
| Pre-request da **coleção** ou da **pasta** | Login e token valem para todas as requisições de baixo |
| Pre-request da **requisição** | Gerar dados (nome aleatório, data) e buscar ids com `pm.sendRequest` |
| Tests da **requisição** | As asserções do enunciado e salvar ids para a próxima requisição |

**Herdar o token:** em vez de colocar o header em toda requisição, defina **uma vez** na aba **Authorization** da coleção ou da pasta: tipo `Bearer Token`, valor `{{ACCESS_TOKEN}}`. Cada requisição fica com **"Inherit auth from parent"**. Na requisição que **não** deve usar token (o cenário de OAuth da MA1 diz "O token de acesso não deve ser usado"), escolha **No Auth**.

---

## 2. O molde de todo teste

```javascript
pm.test("O name da resposta é igual ao name da requisição", function () {   // [1] nome = a frase do enunciado
    pm.expect(pm.response.json().data.name).to.eql("valor esperado");      // [2] uma ou mais verificações
});
```

A mesma coisa com *arrow function*, mais curta (as duas valem):

```javascript
pm.test("Status code is 200", () => pm.response.to.have.status(200));      // [3] uma linha: sem chaves
pm.test("O total é > 0", () => {                                          // [3] várias linhas: com chaves
    pm.expect(pm.response.json().meta.total).to.be.above(0);
});
```

- **[1]** 💡 Escreva no nome **a frase do enunciado**. É ela que aparece no relatório do Newman, e é o que o avaliador lê.
- **[2]** Se um `pm.expect` falha, o teste inteiro falha, e o resto do bloco não roda. É como o `assert` do pytest.
- ⚠️ Código **fora** de um `pm.test` que dá erro derruba o script todo: aparece `SyntaxError in test-script` ou `TypeError` no Newman, e **nenhum** teste do script é contado.

---

## 3. Ler a resposta

| Quero | Código | Exemplo de valor |
|---|---|---|
| Corpo como objeto | `pm.response.json()` | `{ data: {...}, meta: {...} }` |
| Corpo como texto | `pm.response.text()` | `'{"data":...}'` |
| Status HTTP (número) | `pm.response.code` | `200` |
| Status HTTP (texto) | `pm.response.status` | `"OK"` |
| Um header | `pm.response.headers.get("Content-Type")` | `"image/png"` |
| Tamanho do corpo (bytes) | `pm.response.responseSize` | `120303` |
| Bytes crus do corpo | `pm.response.stream` | um `Buffer` (tem `.length`) |
| Tempo de resposta (ms) | `pm.response.responseTime` | `4` |

⚠️ **Status HTTP × `code` do corpo.** A MA2 diz "O **código do Corpo da resposta** é 200". Isso é um campo do JSON, e não o status HTTP:

```javascript
pm.test("O código do Corpo da resposta é 200", () => {
    pm.expect(pm.response.json().code).to.eql(200);              // campo "code" do JSON
});
pm.test("Status code is 200", () => pm.response.to.have.status(200));   // status HTTP
```

💡 **Guarde o JSON numa constante** quando for usar várias vezes:

```javascript
const res = pm.response.json();
pm.test("A mensagem é Successful", () => pm.expect(res.message).to.eql("Successful"));
pm.test("data tem 6 dígitos", () => pm.expect(res.data).to.match(/^\d{6}$/));
```

**Campo aninhado** (`terminationReason.name`, `share.id`): só encadear pontos.

```javascript
pm.expect(pm.response.json().data.share.id).to.eql(3);
```

---

## 4. Ler a requisição

A prova vive comparando "o X da resposta" com "o X **da requisição**". Cada parte da requisição se lê de um jeito:

| Parte | Código |
|---|---|
| Corpo raw (JSON) | `JSON.parse(pm.variables.replaceIn(pm.request.body.raw))` |
| Corpo form-data | `pm.request.body.formdata.get("title")` |
| Arquivo do form-data | `pm.request.body.formdata.find(c => c.key === "file").src` |
| Parâmetro de query (`?nameOrId=0002`) | `pm.request.url.query.get("nameOrId")` |
| Parâmetro de caminho (`/skills/:id`) | veja abaixo ⚠️ |

### ⚠️ O `{{ }}` no corpo

`pm.request.body.raw` devolve o texto **como você escreveu**, com `{{skillName}}` ainda lá. `JSON.parse` disso daria o nome errado. O `pm.variables.replaceIn(...)` troca cada `{{variável}}` pelo valor:

```javascript
pm.test("O name da resposta é igual ao name da requisição", () => {
    const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));   // [1] resolve {{ }} e vira objeto
    pm.expect(pm.response.json().data.name).to.eql(req.name);              // [1] compara com o que foi enviado
});
```

### ⚠️ Parâmetro de caminho: o jeito que funciona no Newman

📘 **Testado:** no Newman, `pm.request.url.variables.get("id")` veio **vazio** no script de teste, e o teste deu `expected 5 to deeply equal NaN`. O Newman já entrega o caminho resolvido em `pm.request.url.path`. Este código funciona dos dois jeitos:

```javascript
pm.test("O id da resposta é igual ao id dos Parâmetros de Caminho", () => {
    const caminho = pm.request.url.path;                                  // [1] ex.: ["api", "admin", "skills", "5"]
    const idDoPath = pm.variables.replaceIn(
        pm.request.url.variables.get("id") || caminho[caminho.length - 1] // [2] se a variável vier vazia, usa o último pedaço
    );
    pm.expect(pm.response.json().data.id).to.eql(Number(idDoPath));      // [3] o path é texto; o id da resposta é número
});
```

- **[1]** Use na URL `{{baseUrl}}/api/admin/skills/:id` e preencha o `id` na tabela **Path Variables** com `{{skillId}}`.
- **[2]** `||` é o "ou": se o da esquerda for vazio, vale o da direita. Para `/shares/:shareId/likes`, o id é o **penúltimo** pedaço: `caminho[caminho.length - 2]`.
- **[3]** ⚠️ `"5" === 5` é `false`, e `to.eql` também diferencia texto de número. Converta com `Number(...)`.

💬 Conferi esse caso só no Newman. Como o relatório da prova sai do Newman, é ele que importa.

---

## 5. pm.expect: frase da prova → código

| Frase do enunciado | Código |
|---|---|
| "O código de status da resposta é 200" | `pm.response.to.have.status(200);` |
| "…é 302" | `pm.response.to.have.status(302);` |
| "X da resposta é igual a Y" | `pm.expect(x).to.eql(y);` |
| "X é igual a \"Aposentado\"" | `pm.expect(x).to.eql("Aposentado");` |
| "O total é > 0" | `pm.expect(total).to.be.above(0);` |
| "O total é > 3" | `pm.expect(total).to.be.above(3);` |
| "O total é igual a 1" | `pm.expect(total).to.eql(1);` |
| "fileSize é maior que 10000 bytes" | `pm.expect(fileSize).to.be.above(10000);` |
| "Os dados são do tipo array" | `pm.expect(data).to.be.an("array");` |
| "data tem 3 itens" | `pm.expect(data).to.have.lengthOf(3);` |
| "O clientId existe" | `pm.expect(obj).to.have.property("clientId");` ou `pm.expect(obj.clientId).to.exist;` |
| "O access_token não é nulo" | `pm.expect(token).to.not.be.null;` |
| "O nome do arquivo é nulo" | `pm.expect(fileName).to.be.null;` |
| "O cabeçalho Location está presente" | `pm.response.to.have.header("Location");` |
| "O content-type é image/png" | `pm.expect(pm.response.headers.get("Content-Type")).to.include("image/png");` |
| "Os dados contêm SHARE_ID" | `pm.expect(listaDeIds).to.include(id);` |
| "data é um número de 6 dígitos" | `pm.expect(String(data)).to.match(/^\d{6}$/);` |
| "has_more é false" | `pm.expect(hasMore).to.eql(false);` |
| "O deleted é igual a false" | `pm.expect(deleted).to.be.false;` |
| "status 200 ou 201" | `pm.expect(pm.response.code).to.be.oneOf([200, 201]);` |

**`eql` × `equal`:** 📘 `equal` compara com `===`, e dois arrays ou objetos iguais **por conteúdo** dão `false`. `eql` compara **o conteúdo**. 💡 Use **`eql`** sempre: funciona para texto, número, array e objeto.

```javascript
pm.expect([1, 2]).to.eql([1, 2]);     // passa
pm.expect([1, 2]).to.equal([1, 2]);   // FALHA: são dois arrays diferentes na memória
```

`to.include("image/png")` em vez de `to.eql`: o header pode vir como `image/png; charset=...`.

---

## 6. Variáveis

### 6.1 Escopos

| Escopo | Gravar | Ler | Fica salvo? | Na prova |
|---|---|---|---|---|
| **Coleção** | `pm.collectionVariables.set("k", v)` | `pm.collectionVariables.get("k")` | Sim, exportado **com a coleção** | Variáveis de **negócio** (ids criados, `allJobTitleIds`, `CODE_VERIFIER`) |
| **Ambiente** | `pm.environment.set("k", v)` | `pm.environment.get("k")` | Sim, no **arquivo de ambiente** | MA2: `NEW_EMAIL`, `ACCESS_TOKEN`, `ADMIN_TOKEN`, `SHARE_ID`… |
| Global | `pm.globals.set` | `pm.globals.get` | Sim | 💡 Evite: não vai na entrega |
| Local (só esta execução) | `pm.variables.set` | `pm.variables.get` | Não | Valores temporários |
| Qualquer escopo | — | `pm.variables.get("k")` | — | Lê do escopo mais próximo |
| Apagar | `pm.collectionVariables.unset("k")` / `pm.environment.unset("k")` | | | Limpar no fim do cenário |

📘 A MA1 manda usar a **variável de coleção** `allJobTitleIds`. A MA2 manda "Salvar Variáveis necessárias nas Variáveis de **ambiente** e definir Variáveis de negócio personalizadas nas Variáveis da **coleção**". ⚠️ O escopo errado custa ponto, mesmo que funcione.

### 6.2 Usar a variável

| Onde | Como |
|---|---|
| URL, header, corpo, Authorization | `{{nome}}` |
| Dentro de um script | `pm.environment.get("nome")` (o `{{ }}` **não** funciona em script) |

### 6.3 Array numa variável

```javascript
// Tests do "Listar Todos": coleta os ids
const ids = pm.response.json().data.map(item => item.id);      // [1] [1, 2, 3]
pm.collectionVariables.set("allSkillIds", JSON.stringify(ids)); // [2] guarda como texto "[1,2,3]"
```

```json
{
    "ids": {{allSkillIds}}
}
```

- **[2]** 💡 Guarde arrays com `JSON.stringify`. Assim, o `{{allSkillIds}}` vira `[1,2,3]` no corpo, que é um JSON válido. **Sem aspas** em volta do `{{ }}` no corpo, senão vira texto `"[1,2,3]"`.
- Para usar de volta num script: `JSON.parse(pm.collectionVariables.get("allSkillIds"))`.

---

## 7. Dados aleatórios

**Variáveis dinâmicas** prontas do Postman, que funcionam direto no corpo ou na URL:

| Variável | Gera (testado) |
|---|---|
| `{{$timestamp}}` | `1798124644`: segundos desde 1970 |
| `{{$guid}}` | `2c9d0170-1930-4eb6-bb92-4ee81db0f039` |
| `{{$randomAlphaNumeric}}` | `l`: **um** caractere só |
| `{{$randomFirstName}}` | `Hardy` |

Num script: `pm.variables.replaceIn("{{$timestamp}}")`.

Quando a prova define o formato exato, escreva o gerador (todos testados por regex no Newman):

```javascript
// "string alfanumérica aleatória de 6 dígitos (a-z, 0-9)" (MA1, Reivindicação)
const chars = "abcdefghijklmnopqrstuvwxyz0123456789";
let nome = "";
for (let i = 0; i < 6; i++) {
    nome += chars.charAt(Math.floor(Math.random() * chars.length));  // [1] posição aleatória de 0 até length-1
}
pm.collectionVariables.set("nome6", nome);

// "8 letras minúsculas aleatórias" (MA2, apelido) e "F_" + 8 letras (MA2, pasta)
let letras = "";
for (let i = 0; i < 8; i++) {
    letras += String.fromCharCode(97 + Math.floor(Math.random() * 26)); // [2] 97 é o código do "a"; +0..25 vai até "z"
}
pm.collectionVariables.set("apelido", letras);
pm.collectionVariables.set("folderName", "F_" + letras);

// "email: auto_{timestamp}@test.com" (MA2), timestamp em SEGUNDOS
pm.environment.set("NEW_EMAIL", "auto_" + Math.floor(Date.now() / 1000) + "@test.com"); // [3]
```

- **[1]** `Math.random()` dá um número de 0 a 0,999…; vezes o tamanho, e `Math.floor` arredonda para baixo.
- **[3]** ⚠️ `Date.now()` é em **milissegundos** (13 dígitos). O exemplo da MA2 (`auto_1767232800@test.com`) tem 10 dígitos: **segundos**. Por isso, `/ 1000`.

---

## 8. Arrays: achar, coletar, conferir

| Quero | Método | Exemplo |
|---|---|---|
| **O primeiro** item que bate | `find` | `data.find(e => e.employeeId === "0002")` |
| **Todos** os que batem | `filter` | `data.filter(f => f.file_name.endsWith(".png"))` |
| Um campo de cada item | `map` | `data.map(item => item.id)` |
| Existe algum? | `some` | `data.some(u => u.email === email)` |
| Todos cumprem? | `every` | `data.every(f => f.del_flag === 3)` |
| Quantos | `.length` | `data.length` |

⚠️ O `find` devolve `undefined` quando nada bate. Acessar `.empNumber` de `undefined` derruba o script. 💡 Confira antes, num teste:

```javascript
const funcionario = res.json().data.find(e => e.employeeId === "0002");
pm.test("funcionário 0002 encontrado", () => pm.expect(funcionario).to.exist);
```

---

## 9. pm.sendRequest: chamar outra interface

É o que a prova chama de *"o Script pré-requisição chama a interface X"* e *"Chame a interface X e verifique…"*.

### 9.1 As duas formas

```javascript
// Forma curta: GET sem header
pm.sendRequest(pm.environment.get("baseUrl") + "/api/auth/verify-code", function (err, res) {
    pm.environment.set("VERIFY_CODE", res.json().data);
});

// Forma completa: método, headers e corpo
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/auth/login",     // [1] a URL inteira (aqui não existe {{ }})
    method: "POST",
    header: { "Content-Type": "application/json" },             // [2] headers num objeto
    body: {
        mode: "raw",
        raw: JSON.stringify({ username: "admin", password: "admin123" })  // [3] corpo como TEXTO
    }
}, function (err, res) {                                       // [4] roda quando a resposta chegar
    pm.environment.set("ACCESS_TOKEN", res.json().data.access_token);
});
```

- **[1]** Monte a URL com `pm.environment.get("baseUrl")`. O `{{baseUrl}}` não é resolvido dentro do script.
- **[2]** Com token: `header: { Authorization: "Bearer " + pm.environment.get("ACCESS_TOKEN") }`.
- **[3]** O `raw` é texto: sempre `JSON.stringify(objeto)`.
- **[4]** `res` tem os mesmos métodos do `pm.response`: `res.json()`, `res.code`, `res.headers`.

Corpo `x-www-form-urlencoded` (o token do OAuth):

```javascript
body: {
    mode: "urlencoded",
    urlencoded: [
        { key: "grant_type", value: "refresh_token" },
        { key: "client_id", value: pm.collectionVariables.get("clientId") }
    ]
}
```

### 9.2 ⚠️ É assíncrono

O `pm.sendRequest` **não espera**: o script continua, e o callback roda depois.

- **Na pré-requisição:** 📘 o Postman espera todos os `pm.sendRequest` terminarem **antes** de enviar a requisição principal. Por isso, a variável gravada no callback já vale para o `{{ }}` da requisição. Testado com o código de verificação e o login.
- **No teste:** se a verificação depende da outra chamada, o `pm.test` tem de ficar **dentro** do callback. Fora dele, ele roda antes da resposta chegar.

```javascript
// "Chame a interface Obter e verifique se o name é igual ao criado"
const criado = pm.response.json().data;
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/admin/skills/" + criado.id,
    method: "GET",
    header: { Authorization: "Bearer " + pm.environment.get("ACCESS_TOKEN") }
}, function (err, res) {
    pm.test("GET devolve o mesmo name", () => {           // DENTRO do callback
        pm.expect(res.json().data.name).to.eql(criado.name);
    });
});
```

### 9.3 Trocar de usuário

Na MA1 (Reivindicação, Licença, Desempenho), uma interface usa o token do **gerente** e outra o do **administrador**. 💡 Guarde **um token por conta** e escolha no header:

```javascript
// Pre-request: loga como gerente e guarda à parte
pm.sendRequest({
    url: pm.environment.get("baseUrl") + "/api/auth/login",
    method: "POST",
    header: { "Content-Type": "application/json" },
    body: { mode: "raw", raw: JSON.stringify({ username: "manager", password: "manager123" }) }
}, function (err, res) {
    pm.environment.set("MANAGER_TOKEN", res.json().data.access_token);
});
```

Na aba Authorization da requisição: `Bearer Token` com `{{MANAGER_TOKEN}}`. 📘 Testado: o post saiu com `employeeId` `0002`, o do gerente.

---

## 10. Datas com moment

📘 O `moment` vem pronto no Postman: `const moment = require("moment");`

| Frase da prova | Código |
|---|---|
| Data de hoje `AAAA-MM-DD` | `moment().format("YYYY-MM-DD")` |
| "O 90º dia a partir de hoje" | `moment().add(90, "days").format("YYYY-MM-DD")` |
| Segunda-feira da semana da data | `moment(data).isoWeekday(1).format("YYYY-MM-DD")` |
| Domingo da semana da data | `moment(data).isoWeekday(7).format("YYYY-MM-DD")` |
| Domingo da semana **anterior** | `moment(data).isoWeekday(7).subtract(7, "days")` |
| "O intervalo entre expire e share é de 14 dias" | `moment(expire).diff(moment(share), "days")` → `14` |
| Data e hora | `moment().format("YYYY-MM-DD HH:mm:ss")` |

**isoWeekday:** semana ISO, de segunda (1) a domingo (7), que é o que a MA1 pede ("segunda a domingo").

```javascript
// "Calcule o intervalo da semana a partir da data do corpo e valide startDate e endDate"
const moment = require("moment");
const req = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
const segunda = moment(req.date).isoWeekday(1).format("YYYY-MM-DD");
const domingo = moment(req.date).isoWeekday(7).format("YYYY-MM-DD");
pm.test("semana de segunda a domingo", () => {
    const data = pm.response.json().data;
    pm.expect(data.startDate).to.eql(segunda);
    pm.expect(data.endDate).to.eql(domingo);
});
```

⚠️ Se a pre-request **e** o teste usam `moment`, os dois escrevem `const moment = require("moment");`. Cada script tem as próprias variáveis.

---

## 11. Criptografia: Base64, MD5, SHA256 e PKCE

📘 O `crypto-js` vem pronto: `const cryptojs = require("crypto-js");`

⚠️ **Não escreva `const CryptoJS = require(...)`.** `CryptoJS` já existe como nome global, e redeclarar dá `SyntaxError: Identifier 'CryptoJS' has already been declared`. Aconteceu nos meus testes. Use outro nome (`cryptojs`).

### 11.1 Imagem da resposta → Base64 e MD5 (MA2 2.3)

```javascript
const cryptojs = require("crypto-js");
const base64 = pm.response.stream.toString("base64");                   // [1] bytes → texto Base64
pm.environment.set("BASE64_IMG", base64);
const md5 = cryptojs.MD5(cryptojs.enc.Base64.parse(base64)).toString();  // [2] MD5 dos BYTES, não do texto
pm.environment.set("BASE64_IMG_MD5", md5);
```

📘 **Conferido:** o MD5 calculado no Postman (`008e8627…`) bateu com o `hashlib.md5` do Python no mesmo arquivo. ⚠️ `cryptojs.MD5(base64)` direto daria o MD5 **do texto Base64**, um valor diferente.

### 11.2 PKCE (MA1, cenário de token)

**PKCE** é uma proteção do OAuth: você inventa um segredo (`code_verifier`), manda só o **hash** dele (`code_challenge`) no consentimento e depois prova que tem o segredo original na troca pelo token.

```javascript
// Pre-request do "Fornecer Consentimento"
const permitidos = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~";  // [1] os caracteres do enunciado
let verifier = "";
for (let i = 0; i < 64; i++) {                                          // [1] entre 43 e 128
    verifier += permitidos.charAt(Math.floor(Math.random() * permitidos.length));
}
pm.collectionVariables.set("CODE_VERIFIER", verifier);                  // [2] o enunciado manda a variável de COLEÇÃO

const cryptojs = require("crypto-js");
const challenge = cryptojs.SHA256(verifier).toString(cryptojs.enc.Base64)  // [3] (b) SHA256 → (c) Base64
    .replace(/=+$/, "")                                                 // [4] tira o "=" do final
    .replace(/\+/g, "-")                                                // [4] "+" vira "-"
    .replace(/\//g, "_");                                               // [4] "/" vira "_"
pm.collectionVariables.set("codeChallenge", challenge);
```

As linhas [4] são, ao pé da letra, o item (c) do enunciado. O `g` no fim da regex troca **todas** as ocorrências.

📘 **Testado:** a API de treino recalcula o hash em Python e só entrega o token se bater, e bateu.

### 11.3 Redirecionamento 302 e o header Location

O enunciado manda **desativar "Automatically follow redirects"**: aba **Settings** da requisição. Sem isso, o Postman segue o 302 e você recebe a página final, sem o header `Location`.

```javascript
pm.test("Status code is 302", () => pm.response.to.have.status(302));
pm.test("O cabeçalho Location está presente", () => pm.response.to.have.header("Location"));

const location = pm.response.headers.get("Location");      // ex.: http://.../callback?code=ab12&state=ok
const code = location.split("code=")[1].split("&")[0];     // pega o que vem depois de "code=" e antes do "&"
pm.collectionVariables.set("authCode", code);
```

⚠️ `new URL(...)` **não existe** no sandbox do Newman (testado: `URL is not defined`). Use `split` ou regex: `location.match(/code=([^&]+)/)[1]`.

---

## 12. Arquivos: imagem e upload

### 12.1 Resposta que é imagem

```javascript
pm.test("O content-type do Cabeçalho da resposta é image/png", () => {
    pm.expect(pm.response.headers.get("Content-Type")).to.include("image/png");
});
pm.test("O tamanho da imagem retornada é maior que 10000 bytes", () => {
    pm.expect(pm.response.responseSize).to.be.above(10000);
});
```

📘 Na MA2, essas respostas **não** são salvas como exemplo (exceção do item 10 das Demandas Gerais).

### 12.2 Upload com form-data

Na aba **Body → form-data**: a chave `file`, troque o tipo de **Text** para **File** e escolha o arquivo. Os outros campos ficam como Text.

```javascript
const res = pm.response.json().data;
const form = pm.request.body.formdata;
pm.test("O título da resposta é igual ao da requisição", () => {
    pm.expect(res.title).to.eql(form.get("title"));                    // campo de texto: .get
});
pm.test("O nome do arquivo é igual ao da requisição", () => {
    const enviado = form.find(campo => campo.key === "file").src;      // caminho do arquivo escolhido
    const nome = enviado.split(/[\\/]/).pop();                         // só o nome: corta em "\" ou "/"
    pm.expect(res.fileName).to.eql(nome);
});
```

⚠️ **O arquivo e o Newman:** a coleção guarda o **caminho** do arquivo (`src`). Rode o Newman com `--working-dir` apontando para a pasta onde o arquivo está, ou o upload sai vazio.

---

## 13. Newman

📘 Na prova: Newman 6.2.1 com `newman-reporter-html`. No seu computador, os dois já estão instalados.

```bat
REM MA1: só a coleção
newman run Module_A1_01.postman_collection.json -r cli,html --reporter-html-export Module_A1_01_TestReport.html

REM MA2: coleção + ambiente; working-dir onde estão os arquivos de upload
newman run Module_A2_01.postman_collection.json -e Module_A2_01.postman_environment.json --working-dir "D:\ma1-media-file" -r cli,html --reporter-html-export Module_A2_01_TestReport.html
```

| Opção | O que faz |
|---|---|
| `-e arquivo` | Usa o ambiente exportado |
| `-r cli,html` | Dois relatórios: na tela e em HTML |
| `--reporter-html-export nome.html` | Nome do arquivo HTML (o da prova é exato) |
| `--working-dir pasta` | Onde procurar os arquivos de upload |
| `--folder "Teste de cenário"` | Roda só uma pasta |
| `-n 3` | Roda a coleção 3 vezes (confere que roda do zero) |
| `--delay-request 200` | Espera 200 ms entre requisições |

**Exportar do Postman:** na coleção, `...` → **Export** → **Collection v2.1**. No ambiente, `...` → **Export**.

**Ler a tabela final:**

```text
│                requests │              41 │               0 │
│            test-scripts │              19 │               0 │
│      prerequest-scripts │              26 │               0 │
│              assertions │              42 │               0 │
```

| Linha | Significa | Se tiver falha |
|---|---|---|
| `requests` | Requisições enviadas, incluindo as dos `pm.sendRequest` | Servidor fora do ar ou URL errada |
| `test-scripts` / `prerequest-scripts` | Scripts executados | **Erro de JavaScript** (`SyntaxError`, `TypeError`): o script nem terminou |
| `assertions` | Cada `pm.test` | Um teste deu falso. A lista numerada embaixo diz qual, com `expected X to deeply equal Y` |

---

## 14. Os erros que eu cometi testando

Todos aconteceram de verdade nos testes deste material, no Newman 6.2.1:

| Sintoma no Newman | Causa | Correção |
|---|---|---|
| `expected 5 to deeply equal NaN` | `pm.request.url.variables.get("id")` veio vazio | Seção 4: usar `pm.request.url.path` |
| `SyntaxError: Identifier 'CryptoJS' has already been declared` | `const CryptoJS = require("crypto-js")` | `const cryptojs = ...` |
| `Using "CryptoJS" is deprecated` | Usar o global `CryptoJS` | `require("crypto-js")` |
| `{{codeChallenge}}` aparecendo **literal** na URL | O script que criava a variável quebrou antes | Ler o `SyntaxError` acima dele; a variável nunca foi criada |
| `400 Bad Request` no token, logo depois | Efeito em cascata do erro anterior | ⚠️ **Corrija sempre a PRIMEIRA falha da lista** |
| `URL is not defined` | `new URL(...)` não existe no sandbox | `split` ou regex |

---

## 15. Fontes

- Provas reais: `1 - Banco de Provas/Xangai 2026/WSC2026_TP11_MA1_actual_pt-BR.pdf` e `MA2`.
- Lista de Infraestrutura: Postman 10.12.0, Newman 6.2.1 com `newman-reporter-html`, Node 22.13.1.
- Trilha de Materiais da treinadora: a meta do Módulo A e as indicações (Postman Academy, TAU "API Test Automation with Postman", Postman Learning Center).
- [Postman Learning Center](https://learning.postman.com/docs/): seções *Scripts* (referência do objeto `pm`) e *Newman* (linha de comando).
- Saída real do Newman 6.2.1 contra a API de treino (este material).
