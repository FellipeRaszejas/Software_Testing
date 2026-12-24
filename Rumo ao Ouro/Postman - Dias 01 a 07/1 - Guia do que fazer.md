# Postman nos dias 01 a 07: guia do que fazer

> Este guia junta o que a trilha "Rumo ao Ouro" pede de Postman nos dias 01 a 07 e o que a prova do **Módulo A** cobra de verdade.
> Os outros dois arquivos desta pasta completam:
> - `2 - Conteúdo - sintaxe do Postman.md`: o JavaScript que a prova pede, frase por frase.
> - `3 - Treino de repetição.md`: blocos para copiar e exercícios com autocorreção.

Marcas: 📘 fato (está no material ou foi testado), 💡 recomendação, 💬 opinião técnica, ⚠️ pegadinha.

## Sumário

1. [O que a trilha pede](#1-o-que-a-trilha-pede)
2. [O que falta e como contornar](#2-o-que-falta-e-como-contornar)
3. [O que a prova do Módulo A cobra](#3-o-que-a-prova-do-módulo-a-cobra)
4. [Roteiro dos 30 minutos, dia a dia](#4-roteiro-dos-30-minutos-dia-a-dia)
5. [Como subir a API de treino](#5-como-subir-a-api-de-treino)
6. [Checklist de entrega da prova](#6-checklist-de-entrega-da-prova)
7. [Versões: a prova e o seu computador](#7-versões-a-prova-e-o-seu-computador)

---

## 1. O que a trilha pede

📘 Em todos os dias, o bloco é **"Postman (manter o Módulo A aquecido)", 30 minutos**. Conteúdo de cada dia no Notion:

| Dia | Tema do dia | O que o bloco de Postman pede |
|---|---|---|
| 01 | Ambiente da prova + Exceções | **MP4 – Postman CRUD**: ler o enunciado, subir a API Mini-HR e começar as primeiras requisições |
| 02 | pytest: primeiros testes | MP4 – Postman CRUD: continuar de onde parou |
| 03 | Dados de teste: CSV, JSON e parametrize | MP4 – Postman CRUD: continuar |
| 04 | Classes, classes de teste e fixtures | MP4 – Postman CRUD: **terminar e gerar o relatório no Newman (`-r cli,html`)** |
| 05 | Testando API com requests | **MP5 – Postman Cenários**: ler o enunciado e começar |
| 06 | Wrapper de requisições (ApiClient) | MP5 – Postman Cenários: continuar |
| 07 | Allure: o relatório que vale ponto | MP5 – Postman Cenários: continuar |

Em resumo: **dias 01 a 04 = CRUD**, a parte "Teste de Interface" da prova; **dias 05 a 07 = Cenários**, a parte "Teste de cenário".

📘 A "Trilha de Materiais" da treinadora define a meta do Módulo A: *scripts de pré-requisição e de teste (`pm.test`, `pm.expect`, `pm.sendRequest`), variáveis de coleção e ambiente, OAuth2/PKCE, Newman com relatório HTML*. Ela também diz que, como você já sabe JavaScript e REST, o foco é a parte de teste do Postman. É exatamente o que os outros dois arquivos cobrem.

---

## 2. O que falta e como contornar

⚠️ Os **enunciados da MP4 e da MP5** e a **API Mini-HR** não estão nem no Notion nem nas suas pastas. Procurei em `Software_Testing` e em `#11 - Teste de Software`. A MP4 já aparecia como "não encontrada" na revisão do Dia 02.

💡 **Recomendação:** peça à treinadora os dois enunciados e a API Mini-HR. Enquanto não chegam, use o que está aqui:

| Falta | Substituto nesta pasta | Por que serve |
|---|---|---|
| Enunciado MP4 (CRUD) | A parte **"Teste de Interface"** da prova real MA1 (seção 3) | 📘 O MP4 é "Postman CRUD", e o "Teste de Interface" da MA1 é um CRUD de 5 interfaces repetido em vários submódulos |
| Enunciado MP5 (Cenários) | A parte **"Teste de cenário"** da MA1 e da MA2 (seção 3) | 📘 O nome coincide com o da prova |
| API Mini-HR | A **API de treino** (`api_treino/api_treino.py`, seção 5) | Imita os dois formatos de resposta das provas e tem login, CRUD, imagem, upload, datas e OAuth com PKCE |

💬 **Opinião técnica:** "Mini-HR" quase certamente é um sistema de RH no estilo do OrangeHRM, que é o alvo da MA1 (módulos Admin, PIM, Licença, Tempo, Desempenho). Por isso, a API de treino usa o formato de resposta dele: `{"data": ..., "meta": {"total": ...}}`.

---

## 3. O que a prova do Módulo A cobra

📘 Lido em `1 - Banco de Provas/Xangai 2026/WSC2026_TP11_MA1` e `MA2` (pt-BR).

### 3.1 A organização (vale ponto antes de qualquer script)

| Item | MA1 (sistema de RH) | MA2 (Hyperspace, disco virtual) |
|---|---|---|
| Nome da coleção | `Module_A1_[num]` | `Module_A2_[num]` |
| Pastas da raiz | `Teste de Interface` e `Teste de cenário` | Iguais |
| Dentro de "Teste de Interface" | Uma pasta por **submódulo** | Uma pasta por **módulo** |
| Nome da requisição de interface | `Número_Interface`, ex.: `03_Atualizar um Título de Cargo` | Só o nome: `Gerar Código de Verificação` |
| Nome da requisição de cenário | Só o nome: `Postar Texto` | Só o nome |
| Ambiente | Não pede | **`Module_A2_[num]`**: variáveis necessárias no **ambiente**, variáveis de negócio na **coleção** |
| Exemplos | Salvar a resposta como **exemplo** em toda interface | Igual, exceto respostas `image/png` |
| Entrega | `D:\swt_project_ma1_[num]\` com `Module_A1_[num].postman_collection.json` e `Module_A1_[num]_TestReport.html` | `D:\swt_project_ma2_[num]\` com a coleção, `Module_A2_[num].postman_environment.json` e `Module_A2_[num]_TestReport.html` |
| Relatório | Newman, HTML | Newman com coleção **e ambiente**, HTML |

`[num]` = número da sua estação, de 01 a 10.

⚠️ No cenário, a pasta tem **só** as interfaces listadas, **na ordem do enunciado**. Uma requisição a mais ou fora de ordem custa ponto.

### 3.2 Teste de Interface: o padrão das 5 requisições (dias 01 a 04)

Na MA1, quase todo submódulo repete **o mesmo CRUD**. Dominando estas 5 asserções, você cobre a maior parte da parte de interface:

| Nº | Interface | Asserções pedidas |
|---|---|---|
| 01 | Criar | Status 200 · `name` da resposta = `name` da requisição |
| 02 | Atualizar ("os dados criados") | Status 200 · `name` da resposta = `name` da requisição |
| 03 | Obter ("os dados criados") | Status 200 · `id` da resposta = `id` do **parâmetro de caminho** |
| 04 | Listar todos | Status 200 · `total` > 0 |
| 05 | Excluir ("os dados criados") | Status 200 · `data` da resposta = `ids` do **corpo da requisição** |

Os submódulos que fogem do padrão trazem as peças mais difíceis:

| Peça | Onde aparece na prova |
|---|---|
| Enviar **imagem** em form-data e comparar nome, tipo e tamanho do arquivo | MA1 Cargo 01 e 02, Funcionário 01 |
| `fileSize` > 10000 bytes; `fileName` nulo | MA1 Cargo 03 e 05 |
| Coletar **todos os IDs** da lista numa variável de coleção e usá-la no Excluir | MA1 Cargo 06 e 07 (`allJobTitleIds`) |
| `data` é um **array**; `total` > 3 ou = 1 | MA1 Funcionário 03, Supervisor 03 |
| **Pré-requisição chamando outra interface** (criar funcionário antes de rescindir) | MA1 Rescisões 01 |
| **Assert chamando outra interface** (GET depois de alterar ou excluir) | MA1 Rescisões 03, Supervisor 02 e 04, Subordinados |
| Campo aninhado: `terminationReason.name`, `reportingMethod.name` | MA1 Rescisões, Supervisor |
| `code` e `message` **no corpo** (não no status HTTP); `data` com 6 dígitos | MA2 inteira |
| Login no script **da pasta** e token salvo no ambiente (`ADMIN_TOKEN`) | MA2 módulos 2 a 5 |
| `content-type` do header = `image/png`; tamanho da imagem > N bytes | MA2 1.5, 2.4, 2.6 |
| Imagem da resposta → **Base64** e **MD5** em variáveis | MA2 2.3 |
| E-mail `auto_{timestamp}@test.com`; 8 letras minúsculas aleatórias | MA2 1.2 |
| Pastas aninhadas e o caminho `0/xxxx/yyyy/zzzz` montado com variáveis | MA2 2.5 |
| Datas: intervalo de 14 dias; "o 90º dia a partir de hoje" | MA2 3.1, 3.3 |

### 3.3 Teste de cenário (dias 05 a 07)

Um cenário é uma **corrente**: o id criado numa requisição é usado na próxima. A prova pede:

| Cenário | Peças novas |
|---|---|
| Buzz (MA1) | Encadear `shareId` e `commentId`; comparar com o **path** |
| Solicitação de Licença (MA1) | Pré-requisição que busca o funcionário com `employeeId = 0002` e usa o `empNumber`; datas do período de licença; **trocar de conta** (token do gerente) |
| Reivindicação (MA1) | Nome aleatório de 6 caracteres `a-z0-9`; **login e logout** na pré-requisição para trocar de usuário |
| Token de acesso (MA1) | **OAuth com PKCE**: `code_verifier`, SHA256, Base64 URL; desligar "Automatically follow redirects"; ler o `code` do header `Location` |
| Planilha de Horas (MA1) | Semana de **segunda a domingo** a partir de uma data; variável de data que anda semana a semana |
| Desempenho (MA1) | Concatenar `firstName + " " + lastName`; logar como o funcionário criado |
| Registro e Login, Arquivo, Administrador (MA2) | Código de verificação na pré-requisição; conferir com outra interface depois |

---

## 4. Roteiro dos 30 minutos, dia a dia

💡 Cada sessão tem a mesma forma: **5 min** de repetição (`3 - Treino de repetição.md`, parte A) → **20 min** de exercício na API de treino → **5 min** rodando no Newman e lendo o resultado.

| Dia | Foco | Exercícios (arquivo 3) | Pronto quando… |
|---|---|---|---|
| 01 | Estrutura da coleção, login e as 2 primeiras interfaces | Coleção `Module_A_Treino`, pastas, ambiente, E1 a E3 | `01_Criar` e `02_Atualizar` passam com o nome aleatório |
| 02 | Obter, Listar e Excluir | E4 a E6 | As 5 interfaces passam **em sequência**, várias vezes seguidas |
| 03 | Variáveis e imagem | E7 a E10 | `allSkillIds` funciona e o teste de imagem confere header e tamanho |
| 04 | Upload e **Newman** | E11 e N1 | `Module_A_Treino_TestReport.html` gerado, 0 falhas |
| 05 | `pm.sendRequest` na pré-requisição e no teste | E12 a E14 | O empNumber do `0002` é encontrado sozinho |
| 06 | Datas, aleatórios e PKCE | E15 a E18 | O cenário de token passa de ponta a ponta |
| 07 | Simulado curto | Desafio final (parte C) | Cenário completo em até 30 min, com o relatório |

⚠️ **Regra de ouro do Newman:** a coleção precisa passar **de ponta a ponta, sozinha, do zero**. Se ela depende de algo que você clicou à mão antes (um id copiado, um token colado), o relatório vai falhar.

---

## 5. Como subir a API de treino

A API está em `api_treino/api_treino.py`. 📘 Ela usa FastAPI e uvicorn, que **já estão no venv do projeto D1**. Não precisa instalar nada.

No terminal do PyCharm, com o venv do D1 ativado:

```bat
cd "C:\Users\Competidor\Desktop\Software_Testing\Rumo ao Ouro\Postman - Dias 01 a 07\api_treino"
python api_treino.py
```

| Item | Valor |
|---|---|
| Endereço | `http://127.0.0.1:18700` (o D1 usa a 18600, então os dois rodam juntos) |
| Documentação | `http://127.0.0.1:18700/docs` (o mesmo `/docs` da prova) |
| Contas | `admin` / `admin123` (employeeId `0001`) · `manager` / `manager123` (`0002`) · `employee` / `employee123` (`0003`) |
| Autenticação | `POST /api/auth/login` devolve `data.access_token`. As outras rotas pedem o header `Authorization: Bearer <token>` |
| Imagem | `GET /autumn.png`: um PNG de ~120 KB. Salve uma cópia pelo navegador para o exercício de upload |
| Dados | Ficam na memória. Reiniciou, voltou ao início |

**Rotas:**

| Método e caminho | Estilo | Para treinar |
|---|---|---|
| `GET /api/auth/verify-code` | MA2 | `code`, `message` e `data` de 6 dígitos |
| `POST /api/auth/login` · `POST /api/auth/logout` | MA2 | Token, troca de usuário |
| `POST /api/admin/skills` · `PUT/GET /api/admin/skills/{id}` · `GET /api/admin/skills` · `DELETE /api/admin/skills` (body `{"ids": [...]}`) | MA1 | O CRUD das 5 interfaces |
| `POST /api/pim/employees` · `GET /api/pim/employees?nameOrId=` · `GET /api/pim/employees/{empNumber}` | MA1 | Buscar funcionário numa lista |
| `GET /api/leave/leave-period` | MA1 | `meta.currentLeavePeriod.startDate` e `endDate` |
| `POST /api/buzz/posts` · `POST /api/buzz/shares/{shareId}/likes` | MA1 | Campo aninhado e path |
| `POST /api/upload/file` (form-data: `file`, `title`) | MA1/MA2 | Upload e comparação de nome, tipo e tamanho |
| `GET /autumn.png` | MA2 | Header `content-type` e tamanho |
| `POST /api/time/timesheets` (body `{"date": "AAAA-MM-DD"}`) | MA1 | Semana de segunda a domingo |
| `POST /api/oauth/clients` · `GET /api/oauth/authorize` · `POST /api/oauth/token` | MA1 | OAuth com PKCE e redirecionamento 302 |

📘 **Conferido:** subi a API e rodei uma coleção com a solução de **todos** os exercícios no Newman 6.2.1, a mesma versão da prova: **41 requisições, 42 asserções, 0 falhas**.

---

## 6. Checklist de entrega da prova

Use no fim de cada sessão de treino, trocando `A1` pelo módulo:

- [ ] Coleção `Module_A1_[num]` com as pastas `Teste de Interface` e `Teste de cenário`
- [ ] Uma pasta por submódulo (interface) e uma por cenário
- [ ] Nomes das requisições seguindo a regra do enunciado (com ou sem número)
- [ ] Cenários com **só** as interfaces pedidas, **na ordem**
- [ ] Toda requisição com pelo menos o teste de status e as asserções do enunciado, com o **nome do teste dizendo o que confere**
- [ ] Exemplo salvo em cada requisição (**Save Response → Save as example**)
- [ ] Ambiente `Module_A2_[num]` criado e exportado (quando o enunciado pede)
- [ ] Coleção roda **do zero** no Newman, 0 falhas inesperadas
- [ ] Coleção exportada no formato **v2.1**, com o nome exato
- [ ] Relatório `Module_A1_[num]_TestReport.html` gerado
- [ ] Tudo em `D:\swt_project_ma1_[num]\` e enviado ao Git dentro do tempo

Comando do relatório (detalhes no arquivo 2, seção 13):

```bat
newman run Module_A1_01.postman_collection.json -r cli,html --reporter-html-export Module_A1_01_TestReport.html
```

---

## 7. Versões: a prova e o seu computador

| | Prova (Lista de Infraestrutura) | Seu computador |
|---|---|---|
| Postman | **10.12.0** | 12.x |
| Newman | **6.2.1**, com `newman-reporter-html` | 6.2.1 com `newman-reporter-html` 1.0.5 (conferido em `AppData\Roaming\npm`) |
| Node | 22.13.1 | 22.13.1 |

⚠️ **A diferença que você vai ver:** no Postman 10.12, os scripts ficam em duas abas, **Pre-request Script** e **Tests**. No 12.x, ficam juntos na aba **Scripts**, com as partes **Pre-request** e **Post-response**. É o mesmo código. Na prova, procure as abas antigas.
