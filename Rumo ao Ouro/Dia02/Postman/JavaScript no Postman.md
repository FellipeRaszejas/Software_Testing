# JavaScript no Postman: onde e como

Objetivo: entender a lógica dos testes do Postman, ligando ao que já sei de pytest. Os prints são do meu Postman, na rota `GET /api/files`, que **não** está entre as 7 que vou fazer.

## 1. A ideia em uma frase

O teste do Postman faz o mesmo que o pytest: **compara o que veio com o que eu esperava**. A diferença é o que está sendo testado:

| | pytest | Postman |
|---|---|---|
| Testa | Uma **função** Python | Uma **resposta HTTP** da API |
| Linguagem | Python | JavaScript |
| "O que veio" | O `return` da função | Status, body e headers da resposta |
| Onde escrevo | Arquivo `test_*.py` | Aba **Tests** do pedido |
| Quando roda | Ao rodar `pytest` | Toda vez que clico em **Send** |

## 2. Onde fica cada coisa

O pedido tem duas abas de script. A diferença entre elas é **quando** o código roda:

| Aba | Roda | Para quê |
|---|---|---|
| **Pre-request Script** | **Antes** de enviar o pedido | Preparar dados: um nome único, um id, uma data |
| **Tests** | **Depois** que a resposta chega | Conferir a resposta |

![Aba Pre-request Script](prints/01_onde_fica_o_pre_request_script.jpg)

![Aba Tests e os Snippets à direita](prints/02_onde_fica_a_aba_tests_e_os_snippets.jpg)

**Snippets** são trechos prontos: um clique escreve o molde no editor. Servem para não decorar a escrita no começo, como os moldes do treino de Python.

Em versões novas do Postman, essas abas aparecem juntas em **Scripts**, com os nomes **Pre-request** e **Post-response**. É a mesma coisa.

## 3. O primeiro teste, peça por peça

Um clique em **Status code: Code is 200** escreve isto:

![Snippet de status inserido](prints/03_snippet_status_200_inserido.jpg)

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});
```

| Peça | O que é | Em Python seria |
|---|---|---|
| `pm` | O "ajudante" do Postman. Tudo começa por ele | Como o `pytest` |
| `pm.test("nome", ...)` | Cria um teste com um nome | `def test_nome():` |
| `function () { ... }` | O bloco que contém o teste. As chaves `{ }` fazem o papel do recuo | O corpo do `def` |
| `pm.response` | A resposta que chegou | O valor que a função devolveu |
| `.to.have.status(200)` | "deve ter o status 200" | `assert status == 200` |
| `;` | Fim da instrução | Não existe em Python |

**Diferença de escrita que mais confunde:** em Python, o recuo decide o bloco. Em JavaScript, quem decide são as **chaves**. O recuo é só para ler melhor.

## 4. Rodar e ler o resultado

Escrevo a URL, clico em **Send** e vejo duas coisas na parte de baixo:

- **Body**: a resposta da API.
- **Test Results (1/1)**: quantos testes passaram do total.

![Send e o body da resposta](prints/04_send_e_test_results_1_de_1.jpg)

![Test Results com PASS](prints/05_CERTO_test_results_pass.jpg)

## 5. Ler uma falha, como no pytest

Acrescentei o snippet **Response body: JSON value check**, sem mudar nada nele:

```javascript
pm.test("Your test name", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData.value).to.eql(100);
});
```

![Test Results com FAIL](prints/06_ERRADO_test_results_fail.jpg)

```text
FAIL  Your test name | AssertionError: expected undefined to deeply equal 100
```

É a mesma leitura do pytest:

| No pytest | No Postman |
|---|---|
| Última linha: `1 passed, 1 failed` | `Test Results (1/2)` |
| `PASSED` e `FAILED` por teste | `PASS` e `FAIL` por teste |
| `AssertionError: assert 1 == 4` | `AssertionError: expected undefined to deeply equal 100` |
| Esquerda: o que veio | `expected undefined`: o que veio |
| Direita: o que eu esperava | `to deeply equal 100`: o que eu esperava |

**Por que veio `undefined`?** O body é `{"files": [], "total": 0}`. Não existe nenhuma chave `value`. Em JavaScript, ler uma chave que não existe dá `undefined`. Em Python, um dict daria `KeyError`.

**Quem está errado?** O **teste**: ele foi copiado do molde sem ajustar. A API está certa.

## 6. As peças novas desse teste

| Peça | O que faz | Em Python seria |
|---|---|---|
| `var jsonData = ...` | Cria uma variável. Também se usa `const` ou `let` | `json_data = ...` |
| `pm.response.json()` | Transforma o body em objeto | `response.json()` |
| `jsonData.total` | Entra na chave `total` com ponto | `json_data["total"]` |
| `pm.expect(veio).to.eql(esperado)` | Confere se é igual | `assert veio == esperado` |
| `.to.include("trecho")` | Confere se contém | `match="trecho"` |

## 7. A lógica para escrever qualquer teste

Antes de escrever, respondo em português:

1. **Qual status** essa resposta deve ter?
2. **Qual chave** do body prova que deu certo, ou qual mensagem prova o erro?
3. **Qual valor** essa chave deve ter?

Cada resposta vira um `pm.test`. Um teste para cada coisa conferida: se um falhar, o nome diz exatamente o quê.

## 8. Exercício

1. No meu Postman, corrijo o teste da seção 5 para conferir que `total` é `0`. Mudo o nome do teste para dizer o que ele confere.
2. Clico em **Send**. O esperado é `Test Results (2/2)`.
3. Troco o `0` por `5`, envio e leio a falha. Depois desfaço.

Depois disso, faço a primeira das 7 rotas, **Renomear arquivo**, respondendo antes às 3 perguntas da seção 7 para o caso certo e para um caso de erro.
