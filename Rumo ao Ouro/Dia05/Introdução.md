# Dia 05: testando API com requests

> **Versão da prova:** `requests` 2.32.5 (venv do D1), Python 3.10.
> **Todo o código deste documento foi executado.** Os exemplos da documentação usam `https://httpbin.org`, um site que **devolve o que você mandou**. Rodei contra uma **cópia local** dele (`http://127.0.0.1:8080`), então as saídas são reais. Para você testar em casa, troque pelo `https://httpbin.org`.
> **Prints:** as prints da pasta `prints` foram tiradas no **seu Postman**, com o `https://httpbin.org` de verdade. Ele devolve o seu IP no campo `origin`, então eu cobri esse valor nas imagens (`[IP ocultado]`).

Marcas, como no Dia 04: ✏️ **sua anotação** (só corrigi a digitação) · 🔧 **correção** · 📘 fato · 💡 recomendação · 💬 opinião técnica · ⚠️ pegadinha. Comentários `# [n]`: o mesmo número liga as linhas do mesmo assunto. Comparações: a versão manual fica à esquerda.

## Sumário

1. [Onde isso aparece na prova](#1-onde-isso-aparece-na-prova)
2. [Os 3 níveis de verificação](#2-os-3-níveis-de-verificação)
3. [Fazer uma requisição](#3-fazer-uma-requisição)
4. [Parâmetros na URL](#4-parâmetros-na-url)
5. [Conteúdo da resposta: bytes, encoding e texto](#5-conteúdo-da-resposta-bytes-encoding-e-texto)
6. [Resposta binária](#6-resposta-binária)
7. [Resposta em JSON e o que acontece quando falha](#7-resposta-em-json-e-o-que-acontece-quando-falha)
8. [Resposta bruta, socket e download](#8-resposta-bruta-socket-e-download)
9. [Cabeçalhos personalizados](#9-cabeçalhos-personalizados)
10. [POST mais complexo: form, texto e JSON](#10-post-mais-complexo-form-texto-e-json)
11. [Enviar arquivos: o form-data do Postman em Python](#11-enviar-arquivos-o-form-data-do-postman-em-python)
12. [Códigos de status](#12-códigos-de-status)
13. [Correções feitas no seu texto](#13-correções-feitas-no-seu-texto)
14. [Fora da prova](#14-fora-da-prova)
15. [Teste rápido](#15-teste-rápido)
16. [Fontes](#16-fontes)

---

## 1. Onde isso aparece na prova

📘 Conferido no projeto D1 (`mock_cloud_drive/test`):

| O que o D1 diz | Onde | O que significa hoje |
|---|---|---|
| *"HTTP client / API-request template code (use requests directly)"* | Topo do `conftest.py` | **Você** escreve as chamadas com `requests`. O conftest não traz nada pronto |
| `BASE_URL = "http://127.0.0.1:18600"` e a fixture `base_url` | `conftest.py` | O endereço que vai no começo de toda URL |
| *"encapsulate them in a reusable wrapper class or method"* | Fim do `conftest.py` | O tema do **Dia 06**: a classe `ApiClient`, com uma chamada `requests` por método |
| `POST /api/upload/file`, *"multipart endpoint (file: UploadFile, path: str as form fields)"* | `test_07` | Upload com `files=` e `data=` ([seção 11](#11-enviar-arquivos-o-form-data-do-postman-em-python)) |
| *"valid file -> status_code 201"*, *"403"*, *"400"*, *"422"* e `body["detail"]` | `test_07` | Os 3 níveis: status, corpo e regra ([seção 2](#2-os-3-níveis-de-verificação)) |

---

## 2. Os 3 níveis de verificação

✏️ **Sua anotação:**
> Você já domina REST; hoje é só traduzir para Python:
> - `requests.post(url, json={...})` → corpo JSON
> - `requests.get(url, params={...})` → query string
> - `resp.status_code`, `resp.json()`
> - Os 3 níveis da prova: **status** (`== 201`), **corpo** (`resp.json()["success"] is True`), **regra** (ex.: pasta duplicada tem que ser recusada)

Um teste de API completo confere os três, nessa ordem:

```python
import requests


def test_criar_pasta(base_url, unique_name):
    nome = unique_name("folder")                                  # [1] nome único (fixture do D1, Dia 04)
    resp = requests.post(f"{base_url}/rota/de/criar", json={"name": nome})   # rota ilustrativa

    assert resp.status_code == 201                                # [2] NÍVEL 1: status
    assert resp.json()["name"] == nome                            # [3] NÍVEL 2: corpo

    repetida = requests.post(f"{base_url}/rota/de/criar", json={"name": nome})
    assert repetida.status_code == 400                            # [4] NÍVEL 3: regra (duplicada é recusada)
```

⚠️ `/rota/de/criar` é **ilustrativa**: as rotas reais você confere no `/docs` do D1. O que importa é a **ordem**: se o status está errado, o corpo provavelmente nem tem o campo, e o `KeyError` esconderia o problema verdadeiro.

---

## 3. Fazer uma requisição

✏️ **Sua anotação:**
> Fazer uma requisição é bem simples: `import requests`. Já está funcionando; basta buscar alguma página agora (e, de preferência, guardar em uma variável). Agora temos um objeto `Response` chamado `github` e podemos obter todas as informações de que precisamos a partir desse objeto. A API simples do requests significa que todas as formas de requisição HTTP são igualmente intuitivas.

```python
import requests

github = requests.get("https://api.github.com/events")              # [1] GET: devolve um objeto Response
github = requests.post("https://httpbin.org/post", data={"key": "value"})   # [2] POST
r = requests.put("https://httpbin.org/put", data={"key": "value"})
r = requests.delete("https://httpbin.org/delete")
r = requests.head("https://httpbin.org/get")       # [3] HEAD: só os cabeçalhos, sem corpo
r = requests.options("https://httpbin.org/get")    # [3] OPTIONS: pergunta quais métodos a rota aceita
```


📘 **Um método para cada verbo HTTP**, como no seletor do Postman. Os 4 que importam para o D1 são `get`, `post`, `put` e `delete`.

⚠️ **[2]** `data=` manda **formulário**, e não JSON. Para a API do D1, que espera JSON, use `json=`. A diferença está na [seção 10](#10-post-mais-complexo-form-texto-e-json).

---

## 4. Parâmetros na URL

✏️ **Sua anotação:**
> Frequentemente, você precisa enviar algum dado na string de consulta da URL. Montando a URL à mão, esses dados seriam pares chave/valor depois de um ponto de interrogação, por exemplo `httpbin.org/get?key=val`. O requests permite passar esses argumentos como um dicionário, com o argumento `params`.

<table>
<tr>
<th>Manual: você monta a URL</th>
<th>Automático: params=</th>
</tr>
<tr>
<td>

```python
url = base + "/get?key1=value1&key2=value2"
r = requests.get(url)
```

</td>
<td>

```python
payload = {"key1": "value1", "key2": "value2"}
r = requests.get(base + "/get", params=payload)
```

</td>
</tr>
</table>

Três vantagens do `params=`, todas testadas:

```python
payload = {"key1": "value1", "key2": ["value2", "value3"], "key3": None}   # [1] lista  [2] None
r = requests.get(base + "/get", params=payload)
print(r.url)
# http://127.0.0.1:8080/get?key1=value1&key2=value2&key2=value3

print(requests.get(base + "/get", params={"q": "a b&c"}).url)               # [3] caracteres especiais
# http://127.0.0.1:8080/get?q=a+b%26c
```

- **[1]** A lista vira a chave **repetida**: `key2=value2&key2=value3`.
- **[2]** `None` **some** da URL. 💡 Útil para filtros opcionais: o mesmo dict serve com e sem o filtro.
- **[3]** O espaço virou `+`, e o `&` virou `%26`. À mão, um `&` dentro do valor seria lido como **um novo parâmetro**. O `params=` escapa sozinho (*URL encoding*).

`r.url` mostra a URL final que foi enviada. 💡 Use `print(r.url)` quando um filtro não funcionar.

**No Postman:** colei a URL com os parâmetros, e a aba **Params** separou sozinha cada par chave/valor, como o `params=` faz no sentido contrário. Repare no `key2` duas vezes e, na resposta, o `"key2"` virando uma lista:

![Params: a lista vira a chave repetida](prints/01_CERTO_params_lista_vira_chave_repetida.jpg)

---

## 5. Conteúdo da resposta: bytes, encoding e texto

✏️ **Suas dúvidas:**
> Não entendi esse trecho. Fiquei confuso no meio do caminho: o que é a codificação e decodificação? O que é o `codecs`? O que é o `encoding`, `text`, `content`? Sei que são referentes ao conteúdo da resposta, mas não consigo visualizá-los.

### A ideia, do zero

📘 **Pela rede só passam bytes**: números de 0 a 255. Não passam letras. Para transformar letras em bytes e de volta, os dois lados precisam combinar uma **tabela**:

| Termo | O que é | Analogia |
|---|---|---|
| **Codificar** (*encode*) | Texto → bytes, usando uma tabela | Escrever uma mensagem em código Morse |
| **Decodificar** (*decode*) | Bytes → texto, usando **a mesma** tabela | Ler o Morse de volta |
| **Encoding** (ou *charset*) | O **nome da tabela**: `utf-8`, `ISO-8859-1` (latin-1), `ascii` | "Morse internacional" |
| **Codec** | O **código Python** que sabe usar uma tabela. O módulo `codecs` é a lista de codecs que o Python conhece | O livro com as regras do Morse |

Em Python:

```python
s = "Relatório ção"
b = s.encode("utf-8")              # [1] codificar: str → bytes
print(b, len(s), len(b))
print(b.decode("utf-8"))           # [2] decodificar com a tabela CERTA
print(b.decode("latin-1"))         # [3] decodificar com a tabela ERRADA
b.decode("ascii")                  # [4] tabela que nem tem esses números
```

```text
b'Relat\xc3\xb3rio \xc3\xa7\xc3\xa3o' 13 16
Relatório ção
RelatÃ³rio Ã§Ã£o
UnicodeDecodeError: 'ascii' codec can't decode byte 0xc3 in position 5: ordinal not in range(128)
```

- **[1]** 13 letras viraram **16 bytes**: em UTF-8, cada letra acentuada ocupa 2 bytes (`ó` = `\xc3\xb3`). O `b'...'` na frente indica o tipo `bytes`.
- **[3]** Com a tabela errada, cada byte do `ó` virou uma letra própria: `Ã³`. Esse texto quebrado tem nome: *mojibake*. Você já viu isso em site com acento estragado.
- **[4]** A tabela ASCII só vai até 127, e `0xc3` é 195. Por isso, ela não consegue nem tentar.

### Os três atributos da resposta

![Do que chega pela rede até o dict: content, encoding, text e json()](imagens/01_bytes_texto_json.png)

| Atributo | Tipo | O que é | Quando usar |
|---|---|---|---|
| `r.content` | `bytes` | O corpo **exatamente** como chegou | Imagem, arquivo, comparar bytes |
| `r.encoding` | `str` | A tabela que o requests **vai usar** para gerar o `r.text` | Só para conferir ou corrigir |
| `r.text` | `str` | `r.content` decodificado com `r.encoding` | Ler HTML ou texto |
| `r.json()` | `dict` / `list` | O texto interpretado como JSON | **API: é o que você usa** |

Saída real, numa resposta com acento:

```text
Content-Type: text/html; charset=utf-8 | encoding adivinhado: utf-8
content: b'Relat\xc3\xb3rio de pastas: a\xc3\xa7\xc3\xa3o'
text   : Relatório de pastas: ação
```

E trocando a tabela de propósito:

```python
r.encoding = "ISO-8859-1"
print(r.text)
# RelatÃ³rio de pastas: aÃ§Ã£o
```

✏️ **Sua anotação:**
> Ao fazer uma requisição, o requests tenta adivinhar a codificação da resposta com base nos cabeçalhos HTTP. A codificação estimada é usada quando você acessa `r.text`. Você pode descobrir qual codificação o requests está usando, e alterá-la, pela propriedade `r.encoding`.

📘 **De onde vem o "adivinhar":** do `charset` no header `Content-Type`. Testado no 2.32.5:

| `Content-Type` da resposta | `r.encoding` |
|---|---|
| `text/html; charset=utf-8` | `utf-8` |
| `application/json` (sem charset) | `utf-8` |
| `text/plain` (sem charset) | ⚠️ `ISO-8859-1` |

A última linha é a pegadinha: texto sem `charset` vira latin-1 por regra antiga do HTTP, e o acento quebra. **Para a prova:** a API do D1 responde JSON, e `r.json()` decodifica certo. Você quase nunca vai mexer em `r.encoding`.

✏️ **Sua anotação (com a correção 🔧):**
> Se você alterar a codificação, o requests usará o novo valor de `r.encoding` sempre que você chamar `r.text`. HTML e XML podem declarar a própria codificação dentro do corpo do arquivo. Nesses casos, você deve usar **`r.content`** para encontrar a codificação e, em seguida, definir **`r.encoding`**. Isso permitirá usar **`r.text`** com a codificação correta.

🔧 **Correção:** o seu texto dizia "`r.content.encoding`" e "`r.text.encoding`". Esses atributos não existem: o tradutor juntou duas palavras. O passo a passo é: (1) ler os bytes em `r.content` e achar o charset declarado no HTML; (2) definir `r.encoding`; (3) ler `r.text`. É coisa de raspar página HTML, não de testar API.

O parágrafo sobre registrar um codec próprio no módulo `codecs` está na [seção 14](#14-fora-da-prova).

---

## 6. Resposta binária

✏️ **Sua anotação:**
> Você também pode acessar o corpo da resposta em bytes, para respostas que não sejam de texto. As codificações de transferência `gzip` e `deflate` são decodificadas automaticamente para você.

```python
r = requests.get(base + "/image/png")
print(r.headers["Content-Type"], len(r.content), r.content[:8])
# image/png 8090 b'\x89PNG\r\n\x1a\n'
```

- `len(r.content)` é o **tamanho em bytes**: o mesmo número que o Postman chama de `responseSize`.
- `b'\x89PNG\r\n\x1a\n'` é a **assinatura** de todo PNG (Dia 04, seção 22.6).
- **gzip e deflate:** o servidor pode **comprimir** a resposta para gastar menos rede. O requests descomprime sozinho: o `r.content` já chega descomprimido.

📘 **Para a prova:** conferir que um download devolveu o arquivo certo é comparar bytes: `assert r.content == open(caminho, "rb").read()`, ou comparar o tamanho e o MD5. O exemplo com `PIL` (abrir como imagem) está na [seção 14](#14-fora-da-prova).

---

## 7. Resposta em JSON e o que acontece quando falha

✏️ **Sua anotação:**
> Existe um decodificador JSON integrado, caso você esteja trabalhando com dados JSON: `variavel.json()`. O que acontece se falhar também não está tão claro na minha mente.

São **dois** tipos de falha diferentes.

### Falha 1: o corpo não é JSON → exceção

✏️ **Sua anotação:**
> Caso a decodificação JSON falhe, `variavel.json()` lança uma exceção. Por exemplo, se a resposta tiver o código 204 (sem conteúdo) ou contiver JSON inválido. A exceção é "encapsulada", o que dá interoperabilidade entre as várias exceções que versões diferentes do Python e bibliotecas de JSON podem lançar.

```python
r = requests.get(base + "/status/204")                  # [1] 204 = sucesso SEM corpo
print(r.status_code, repr(r.text))
try:
    r.json()
except requests.exceptions.JSONDecodeError as e:        # [2] a exceção "encapsulada"
    print(type(e).__name__, "|", e, "| é ValueError?", isinstance(e, ValueError))
```

```text
204 ''
JSONDecodeError | Expecting value: line 1 column 1 (char 0) | é ValueError? True
```

- **[1]** O corpo é `''` (vazio). Não existe JSON para interpretar.
- **[2]** **Encapsulada** = o requests "embrulha" o erro numa exceção **dele**, a `requests.exceptions.JSONDecodeError`, seja qual for a biblioteca de JSON por baixo. Assim, você captura **um** nome só. Ela também é um `ValueError`: `except ValueError` pega.
- `Expecting value: line 1 column 1 (char 0)` = "esperava um valor JSON logo no primeiro caractere". 💡 Quando aparecer esse erro, olhe o `r.status_code` e o `r.text`: quase sempre o servidor devolveu vazio, HTML ou uma página de erro.

### Falha 2: o JSON funciona, mas a resposta é de erro

✏️ **Sua anotação:**
> É importante observar que o sucesso da chamada `variavel.json()` **não** indica o sucesso da resposta. Alguns servidores devolvem um objeto JSON em caso de falha (por exemplo, detalhes do erro com HTTP 500), e esse JSON será decodificado e retornado. Para verificar se a requisição foi bem-sucedida, use `r.raise_for_status()` ou confira se `r.status_code` é o esperado.

🔧 **Correção:** o seu texto tinha "`get_request_before_success()`". Essa função não existe; é lixo do tradutor. As duas opções reais são `r.raise_for_status()` e conferir o `r.status_code`.

📘 **É exatamente o caso do D1:** a API FastAPI responde **JSON também nos erros**. O `test_07` pede `body["detail"]` num 403 e num 400. Ali, `r.json()` funciona **e** a resposta é de erro, e é isso que você quer testar:

```python
assert resp.status_code == 400                          # [1] primeiro: o status esperado
assert resp.json()["detail"] == "File cannot be empty"  # [2] depois: a mensagem no corpo
```

⚠️ **Em teste, prefira `assert r.status_code == …` ao `raise_for_status()`**. O `raise_for_status()` lança exceção em **todo** 4xx e 5xx, e no D1 muitos testes **esperam** um 400 ou 403 de propósito.

---

## 8. Resposta bruta, socket e download

✏️ **Suas dúvidas:**
> O que é o socket do servidor e como ele será usado na minha prova? E para que eu iria querer obter essa resposta? Como assim, download? Podemos fazer instalações por request também?

**Socket** é o "cano" aberto entre o seu programa e o servidor: a conexão de rede por onde os bytes passam. Normalmente, o requests lê tudo o que vem pelo cano, monta o `r.content` e fecha. Com `stream=True`, ele **para** depois dos cabeçalhos e deixa você ler o corpo aos poucos.

```python
r = requests.get(base + "/bytes/16", stream=True)   # [1] não baixa o corpo ainda
print(r.raw)                                         # [2] o objeto que lê direto do socket
print(r.raw.read(10))                                # [3] lê os 10 primeiros bytes
```

```text
<urllib3.response.HTTPResponse object at 0x7ff58f053970>
b'Y$\x14jA\xabu\xd2\xb1\\'
```

🔧 **Correção:** o seu texto tinha "`$_SOFTWARE_RESPONDING` stream=True". O `$_SOFTWARE_RESPONDING` é lixo do tradutor. O argumento é só **`stream=True`**.

| Pergunta | Resposta |
|---|---|
| Para que serve? | Arquivos **grandes**: em vez de pôr 2 GB na memória de uma vez, você vai gravando pedaço por pedaço (*chunk*) num arquivo |
| Na prova? | 💬 **Não deve precisar.** Os arquivos do D1 são pequenos, e `r.content` resolve |
| Download é instalação? | **Não.** Download é só **receber bytes e salvar num arquivo**. Instalar é o `pip` desempacotar e registrar um pacote. O requests só transfere dados; ele não executa nem instala nada |

O laço da documentação, comentado:

```python
with open(filename, "wb") as fd:                    # [1] "wb": escrever BYTES
    for chunk in r.iter_content(chunk_size=128):    # [2] pedaços de 128 bytes, já descomprimidos
        fd.write(chunk)                             # [3] grava cada pedaço
```

`r.iter_content` × `r.raw`: 📘 o `iter_content` **descomprime** o gzip; o `raw` entrega os bytes **ainda comprimidos**, como vieram. Use o `iter_content`.

---

## 9. Cabeçalhos personalizados

✏️ **Sua anotação:**
> Se você quiser adicionar cabeçalhos HTTP a uma requisição, basta passar um `dict` no parâmetro `headers`. Por exemplo, nós não especificamos o nosso *user-agent* no exemplo anterior. **Explique cada campo.**

```python
url = "https://api.github.com/some/endpoint"     # [1] a rota
headers = {"user-agent": "my-app/0.0.1"}         # [2] dict: nome do cabeçalho → valor
r = requests.get(url, headers=headers)           # [3] o requests junta os seus aos dele
```

| Campo | O que é |
|---|---|
| `headers` | Um `dict` comum. Cada chave é o **nome** de um cabeçalho, e cada valor é o **conteúdo** dele |
| `"user-agent"` | O cabeçalho que diz **quem está fazendo a requisição**: o navegador, o Postman, o seu script. Maiúsculas e minúsculas não importam nos nomes de cabeçalho |
| `"my-app/0.0.1"` | O valor: o padrão é `nome-do-programa/versão` |

Saída real, olhando o que o servidor recebeu:

```text
com headers=:  'User-Agent': 'my-app/0.0.1'
sem headers=:  'User-Agent': 'python-requests/2.32.5'
```

Sem o seu `headers`, o requests manda `python-requests/2.32.5`. O Postman manda `PostmanRuntime/...`.

**No Postman:** aba **Headers**, linha `User-Agent` = `my-app/0.0.1`. O `/headers` do httpbin devolve os cabeçalhos que ele recebeu, e lá está o valor trocado. Sem essa linha, apareceria `PostmanRuntime/7.57.0`:

![Header User-Agent personalizado](prints/02_CERTO_header_user_agent_personalizado.jpg)

 O cabeçalho que você **vai** usar em API é o de autenticação: `headers={"Authorization": "Bearer " + token}`, o mesmo do Postman.

### As regras de prioridade, explicadas

✏️ **Sua anotação (resumida):**
> Os cabeçalhos personalizados têm menos prioridade do que fontes de informação mais específicas: o `Authorization` de `headers=` é sobrescrito por credenciais no arquivo `.netrc`, que por sua vez são sobrescritas pelo parâmetro `auth=`; o `Authorization` é removido se você for redirecionado para outro servidor; `Proxy-Authorization` é substituído pelas credenciais de proxy da URL; `Content-Length` é substituído quando o requests consegue calcular o tamanho.

| Regra | Em português simples | Importa na prova? |
|---|---|---|
| `headers=` < `.netrc` < `auth=` | Se você passar a senha de mais de um jeito, vale o mais específico. O `.netrc` é um arquivo de senhas no computador | Não: use só `headers=` |
| `Authorization` some no redirecionamento para outro servidor | Proteção: o seu token não vaza para outro site | Não |
| `Content-Length` recalculado | O requests mede o corpo e escreve o tamanho certo | Não: por isso você nunca escreve esse cabeçalho |

✏️ **Sua anotação:**
> Além disso, o requests não muda de comportamento por causa dos cabeçalhos que você coloca. Eles são simplesmente repassados para a requisição final.

### "Que tipos são esses?"

✏️ **Sua anotação:**
> Todos os valores de cabeçalho devem ser do tipo `string`, `bytestring` ou `unicode`. Embora permitido, recomenda-se evitar valores `unicode`.

| Termo da documentação | Em Python 3 | Exemplo |
|---|---|---|
| *string* / *unicode* | `str` (todo `str` do Python 3 é Unicode) | `"Bearer abc"` |
| *bytestring* | `bytes` | `b"Bearer abc"` |

"Evitar unicode" quer dizer: evite **letras fora do ASCII** (acento, emoji) em valores de cabeçalho. 📘 **Testado:** passar um **número** dá erro:

```text
InvalidHeader: Header part (5) from ('X-Numero', 5) must be of type str or bytes, not <class 'int'>
```

💡 Converta com `str(...)`: `headers={"X-Numero": str(5)}`.

---

## 10. POST mais complexo: form, texto e JSON

✏️ **Sua pergunta:** *"Por que essa requisição é mais complexa?"*

Porque, no POST, **você escolhe o formato do corpo**, e o servidor precisa receber o formato que espera. O GET não tem corpo. Os três jeitos, com o que o servidor recebeu de verdade:

| Você escreve | O corpo vai como | `Content-Type` enviado | O servidor recebeu |
|---|---|---|---|
| `data={"key1": "value1", "key2": "value2"}` | Formulário HTML: `key1=value1&key2=value2` | `application/x-www-form-urlencoded` | `form: {'key1': 'value1', 'key2': 'value2'}`, `json: None` |
| `json={"some": "data"}` | JSON: `{"some": "data"}` | `application/json` | `form: {}`, `json: {'some': 'data'}` |
| `data=json.dumps({"some": "data"})` | O texto, do jeito que está | ⚠️ **nenhum** (`None`) | `json: {'some': 'data'}`, mas o servidor não foi avisado de que era JSON |

📘 São as mesmas opções da aba **Body** do Postman: `x-www-form-urlencoded`, `raw` com JSON e `raw` com Text.

**No Postman, os três jeitos, com o mesmo `POST https://httpbin.org/post`:**

**1. `x-www-form-urlencoded`** = `data={...}`. Os campos chegam em `"form"`, e o `"json"` fica `null`:

![POST x-www-form-urlencoded: vai em form](prints/03_CERTO_post_x_www_form_urlencoded_vai_em_form.jpg)

**2. `raw` + `JSON`** = `json={...}`. O Postman manda `Content-Type: application/json` (linha 7 da resposta):

![POST raw JSON: Content-Type application/json](prints/04_CERTO_post_raw_json_content_type_application_json.jpg)

**3. ⚠️ ERRADO: `raw` + `Text` com um JSON dentro** = `data=json.dumps(...)`. O texto é o mesmo, mas o `Content-Type` vai como `text/plain`: o servidor não é avisado de que é JSON. Uma API FastAPI responderia **422**:

![ERRADO: raw Text com JSON vai como text/plain](prints/05_ERRADO_raw_text_com_json_vai_como_text_plain.jpg)

A única diferença entre a 2ª e a 3ª print é o seletor **Text ▾ / JSON ▾** ao lado do `binary`. É um erro fácil de cometer na prova.

💡 **Para a API do D1 (FastAPI), use `json=`.** O FastAPI lê o corpo como JSON. Com `data=`, a rota que espera JSON responde **422**.

✏️ **Sua anotação:**
> O argumento `data` também pode ter vários valores para a mesma chave: uma lista de tuplas ou um dicionário com listas como valores. É útil quando o formulário tem vários campos com o mesmo nome.

```python
r1 = requests.post(base + "/post", data=[("key1", "value1"), ("key1", "value2")])
print(r1.json()["form"])
# {'key1': ['value1', 'value2']}
```

✏️ **Sua anotação:**
> Observe que o `json` é ignorado se `data` ou `files` forem passados.

⚠️ Não misture `json=` com `files=`. Num upload, os campos extras vão em `data=` (próxima seção).

---

## 11. Enviar arquivos: o form-data do Postman em Python

✏️ **Seu pedido:** *"Explique o código do Postman daqui."* O `files=` é o **form-data** do Postman.

<table>
<tr>
<th>Postman: Body → form-data</th>
<th>requests: files= e data=</th>
</tr>
<tr>
<td>

| KEY | Tipo | VALUE |
|---|---|---|
| `file` | **File** | `report.csv` (escolhido no botão) |
| `path` | Text | `/docs` |

</td>
<td>

```python
with open("report.csv", "rb") as f:
    r = requests.post(
        base + "/post",
        files={"file": f},        # linha tipo File
        data={"path": "/docs"},   # linha tipo Text
    )
```

</td>
</tr>
</table>

Saída real:

```text
files: {'file': 'some,data,to,send\nanother,row,to,send\n'} | form: {'path': '/docs'} | CT: multipart/form-data; boundary=5c0c7097de...
```

### Como é o corpo multipart por dentro

**Multipart** = um corpo dividido em **partes**, uma por campo, separadas por uma linha-fronteira (*boundary*). Este é o corpo real que o requests montou para um campo de texto e um arquivo:

```text
--9e51e81e3fe2bdcc8a436b8830d5efb5
Content-Disposition: form-data; name="path"

/
--9e51e81e3fe2bdcc8a436b8830d5efb5
Content-Disposition: form-data; name="file"; filename="a.txt"
Content-Type: text/plain

oi
--9e51e81e3fe2bdcc8a436b8830d5efb5--
```

- Cada parte começa com `--` + a fronteira.
- `name="path"` é a **KEY** do Postman. O arquivo tem também o `filename`.
- O `--` no fim da última fronteira fecha o corpo.
- O Postman monta **exatamente** isso quando você usa form-data. Você nunca escreve à mão.

**No Postman:** form-data com `path` (Text) = `/docs` e `file` (File) = `arquivo_teste.txt`. O `Content-Type` enviado é `multipart/form-data; boundary=----...`: a mesma fronteira do corpo acima.

![form-data vira multipart com boundary](prints/06_CERTO_form_data_vira_multipart_com_boundary.jpg)

Descendo na resposta: o **arquivo** chegou em `"files"`, e o **campo de texto** em `"form"`, como no `files=` + `data=` do requests:

![form-data: arquivo em files, texto em form](prints/07_CERTO_form_data_arquivo_em_files_e_texto_em_form.jpg)

Dois detalhes da print:

- `"conteudo de teste\r\n"`: o arquivo foi criado no Windows, que termina a linha com `\r\n`. Os bytes foram enviados **exatamente** como estão no disco. É isso que o `"rb"` garante no Python (veja "Por que `"rb"`", mais abaixo).
- O ⚠️ amarelo ao lado do arquivo é o aviso do Postman de que o arquivo está **fora da pasta de trabalho** dele. No Newman, isso é o que o `--working-dir` resolve.

### As formas da tupla

✏️ **Sua anotação:**
> Você pode definir o nome do arquivo, o tipo de conteúdo e os cabeçalhos explicitamente.

```python
files = {"file": f}                                          # [1] só o arquivo: o nome vem do arquivo aberto
files = {"file": ("report.csv", f)}                          # [2] (nome, arquivo)
files = {"file": ("report.csv", f, "text/csv")}              # [3] (nome, arquivo, tipo)
files = {"file": ("report.xls", f, "application/vnd.ms-excel", {"Expires": "0"})}   # [4] + cabeçalhos da parte
files = {"file": ("report.csv", "some,data,to,send\n")}      # [5] um TEXTO enviado como se fosse arquivo
files = {"file": ("vazio.txt", b"")}                         # [6] arquivo de 0 byte
```

| Posição | O que é | No Postman |
|---|---|---|
| 1ª | Nome do arquivo que o servidor vai ver | O nome do arquivo escolhido |
| 2ª | O conteúdo: arquivo aberto, `bytes` ou `str` | O arquivo |
| 3ª | O tipo (*MIME type*): `text/csv`, `image/png` | A coluna **Content-Type** do form-data (escondida por padrão) |
| 4ª | Cabeçalhos extras só desta parte | Raro |

📘 **[5] e [6] foram testados** (`{'file': 'some,data\n'}` e `{'file': ''}`). 💡 Eles evitam criar arquivos no disco. Para arquivos de verdade, lembre do `tmpdir` e do `tmp_path` (Dia 04, seção 22).

### Por que `"rb"`

✏️ **Sua anotação:**
> É altamente recomendável abrir os arquivos em modo binário. O requests pode tentar preencher o `Content-Length` com o número de bytes do arquivo, e podem ocorrer erros se o arquivo for aberto em modo texto.

Em modo texto, o Python **decodifica** o arquivo (seção 5) e, no Windows, ainda pode trocar quebras de linha. O número de **letras** deixa de bater com o número de **bytes**. Com `"rb"`, vai exatamente o que está no disco. 💡 Use `with open(...) as f:` para o arquivo ser **fechado** no fim.

O pacote `requests-toolbelt`, para arquivos enormes, está na [seção 14](#14-fora-da-prova).

---

## 12. Códigos de status

```python
r = requests.get(base + "/get")
print(r.status_code)                          # 200
print(r.status_code == requests.codes.ok)     # True: requests.codes é uma tabela de nomes para os números

bad_r = requests.get(base + "/status/404")
print(bad_r.status_code, bad_r.ok)            # 404 False: .ok é True para qualquer código abaixo de 400
bad_r.raise_for_status()
```

```text
requests.exceptions.HTTPError: 404 Client Error: NOT FOUND for url: http://127.0.0.1:8080/status/404
```

E num 200, `r.raise_for_status()` devolve `None` (não faz nada).

**No Postman:** `GET https://httpbin.org/status/404`. Status **404 Not Found** em vermelho e corpo **vazio** (só a linha 1). Neste caso, o `r.json()` do Python daria o `JSONDecodeError` da [seção 7](#7-resposta-em-json-e-o-que-acontece-quando-falha), porque não existe JSON para interpretar:

![Resposta de erro 404 com corpo vazio](prints/08_RESPOSTA_DE_ERRO_404_com_corpo_vazio.jpg)

✏️ **Sua anotação (corrigida):**
> Mas, como o nosso `status_code` para `r` era 200, quando chamamos `raise_for_status()` obtemos `None`.

**Os códigos que o D1 usa** (vindos do `test_07`):

| Código | Nome | Quem recusou, no D1 |
|---|---|---|
| 200 / 201 | OK / Created | Ninguém: deu certo (201 = algo foi **criado**) |
| 400 | Bad Request | A **regra** do sistema (o *core*): ex.: arquivo vazio |
| 403 | Forbidden | Regra de **permissão**: ex.: nome com palavra sensível |
| 404 | Not Found | O recurso não existe |
| 422 | Unprocessable Entity | O **FastAPI**, antes da regra: faltou campo ou o formato está errado |

É o mesmo "400 × 422: quem recusou?" do seu `Remember - Rumo ao Ouro.md`.

---

## 13. Correções feitas no seu texto

| Seção | Estava | Ficou | Por quê |
|---|---|---|---|
| 3 | `request.post(...)` | `requests.post(...)` | Sem o "s" dá `NameError` |
| 5 | `r.content.encoding` e `r.text.encoding` | Usar `r.content` para achar o charset, definir `r.encoding` e ler `r.text` | Esses atributos não existem |
| 7 | `get_request_before_success()` | `r.raise_for_status()` ou conferir `r.status_code` | A função não existe |
| 8 | `$_SOFTWARE_RESPONDING stream=True` | `stream=True` | Lixo do tradutor |
| 12 | "como o nosso status_code for rera 200" | "como o nosso `status_code` para `r` era 200" | Digitação |

**Digitação:** precosamos → precisamos · paramrtros → parâmetros · Frequemente → Frequentemente · UR → URL · fonecidos → fornecidos · decoficados → decodificados · decodifcador → decodificador · excessão / execeções → exceção / exceções · usurá → usará · voxê → você · vizualiza-los → visualizá-los.

---

## 14. Fora da prova

💬 Coisas das suas anotações que o D1 não usa:

| Tema | Por que não precisa |
|---|---|
| Registrar um **codec** próprio no módulo `codecs` | A API responde UTF-8 e JSON |
| `PIL` / `Image.open(BytesIO(r.content))` | Abrir a imagem é tarefa do Pillow; o teste compara bytes, tamanho ou MD5 |
| Brotli (`br`) | Mais um tipo de compressão; precisa de biblioteca extra e o requests trata sozinho |
| `r.raw` e `stream=True` | Para arquivos muito grandes |
| `.netrc` e prioridade do `auth=` | Use `headers={"Authorization": ...}` |
| `requests-toolbelt` (upload em fluxo) | Pacote extra, para uploads enormes |

---

## 15. Teste rápido

1. Qual a diferença entre `data=` e `json=` num POST? Qual usar na API do D1?
2. O que `params={"q": None}` coloca na URL?
3. Qual o tipo de `r.content`, de `r.text` e de `r.json()`?
4. O que é encoding? O que acontece com a tabela errada?
5. `r.json()` deu `JSONDecodeError: Expecting value: line 1 column 1`. O que você olha primeiro?
6. `r.json()` funcionou. Isso garante que a requisição deu certo?
7. Por que não usar `raise_for_status()` num teste que espera 400?
8. Qual linha do form-data do Postman vira `files=`, e qual vira `data=`?
9. Por que abrir o arquivo com `"rb"`?
10. 400 ou 422: quem recusou em cada um?

<details>
<summary>Respostas</summary>

1. `data=` manda formulário (`x-www-form-urlencoded`); `json=` manda JSON com `Content-Type: application/json`. Na API do D1, `json=` (e `files=` + `data=` no upload).
2. Nada: chave com `None` some da URL.
3. `bytes`, `str` e `dict` (ou `list`).
4. É a tabela que transforma bytes em letras. Com a tabela errada, o acento quebra (`Relatório` vira `RelatÃ³rio`) ou dá `UnicodeDecodeError`.
5. O `r.status_code` e o `r.text`: o corpo veio vazio, em HTML ou com uma página de erro.
6. Não. A API do D1 devolve JSON também nos erros (`{"detail": ...}`). Confira o `status_code`.
7. Porque ele lança exceção em todo 4xx, e o teste quer justamente conferir o 400.
8. A linha tipo **File** vira `files=`; as linhas tipo **Text** viram `data=`.
9. Para mandar os bytes exatos do disco: com o tamanho certo e sem conversão de texto.
10. 400: a regra do sistema (core). 422: o FastAPI, antes da regra, porque o formato ou o campo estava errado.

</details>

---

## 16. Fontes

- [Requests: Quickstart (documentação oficial)](https://requests.readthedocs.io/en/latest/user/quickstart/): o texto das suas anotações.
- Projeto D1: `test/conftest.py` e `test/test_upload_download.py` (`test_07`).
- Saídas reais: requests 2.32.5 e Python 3.10, contra uma cópia local do httpbin.
