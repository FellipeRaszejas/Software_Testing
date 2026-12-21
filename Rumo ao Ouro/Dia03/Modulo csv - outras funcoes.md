# Módulo csv: as outras funções

Complemento do [Conteúdo do dia 03](Cont%C3%A9udo.md). Aqui está **o resto** da [página oficial do módulo `csv`](https://docs.python.org/pt-br/3/library/csv.html), com duas aplicações para cada item. Todos os exemplos foram executados no **Python 3.10**, a versão da prova, e a saída abaixo de cada um é a real.

Os exemplos usam `io.StringIO`, que **finge ser um arquivo aberto**, para cada código rodar sozinho, sem precisar criar arquivos. Com um arquivo de verdade, troque o `io.StringIO(...)` por `open(..., newline="")`.

## O que ficou de fora

**Já está no Conteúdo do dia 03:** `reader`, `writer`, `DictReader`, `DictWriter`, `writerow`, `writeheader`, os parâmetros `fieldnames`, `restkey`, `restval` e `extrasaction`, o `QUOTE_MINIMAL` e o `newline=''`.

**Não existe ou funciona diferente no Python 3.10:**

| Item da página | Desde | No 3.10 |
|---|---|---|
| `csv.QUOTE_NOTNULL` | 3.12 | Não existe: `AttributeError` |
| `csv.QUOTE_STRINGS` | 3.12 | Não existe: `AttributeError` |
| `escapechar` ou `quotechar` vazio proibido | 3.11 | É aceito sem erro |
| `open` lendo em UTF-8 por padrão | 3.15 | Usa a codificação do sistema. Veja a seção 15 |
| Regra de desempate do `Sniffer` pelo atributo `preferred` | Texto novo da página, ainda sem tradução | Não confirmei que o 3.10 segue essa regra. Ficou de fora |

## Sumário

1. `csv.register_dialect`: dar nome a um formato
2. `csv.list_dialects`: quais nomes existem
3. `csv.get_dialect`: consultar um formato
4. `csv.unregister_dialect`: remover um formato
5. `csv.field_size_limit`: tamanho máximo de um campo
6. Dialetos prontos: `excel`, `excel_tab` e `unix_dialect`
7. Parâmetros de formatação: `delimiter`, `quotechar`, `skipinitialspace` e `lineterminator`
8. Aspas dentro do valor: `doublequote` e `escapechar`
9. Constantes de `quoting`: quando colocar aspas
10. `strict` e a exceção `csv.Error`
11. `csv.Sniffer`: descobrir o formato sozinho
12. Objetos reader: `next()`, `line_num` e `dialect`
13. `DictReader.fieldnames`: os nomes das colunas
14. Objetos writer: `writerows`, `dialect` e o valor de retorno
15. `encoding` no `open`
16. Ler CSV de uma string ou de uma lista

---

## 1. `csv.register_dialect`: dar nome a um formato

Guarda um conjunto de parâmetros de formatação com um **nome**. Depois, basta passar esse nome ao `reader` ou ao `writer`, em vez de repetir `delimiter`, `quotechar` e os outros a cada vez.

**Sintaxe:**

```python
csv.register_dialect(nome, dialect='excel', **fmtparams)
```

### Aplicação 1: Planilha brasileira, separada por ponto e vírgula

```python
import csv
import io

# [1] Registra o formato uma vez, com um nome
csv.register_dialect("brasil", delimiter=";")

# [2] io.StringIO finge ser um arquivo aberto, só para o exemplo rodar sozinho
arquivo = io.StringIO("produto;preco\ncafé;12,50\npão;0,75\n")

# [3] Usa o formato pelo nome
for linha in csv.reader(arquivo, dialect="brasil"):
    print(linha)
```

Saída:

```text
['produto', 'preco']
['café', '12,50']
['pão', '0,75']
```

### Aplicação 2: Um nome para cada sistema com que você troca arquivos

```python
import csv
import io

# [1] Dois sistemas, dois formatos diferentes
csv.register_dialect("estoque", delimiter="|")
csv.register_dialect("financeiro", delimiter="\t")

estoque = io.StringIO("sku|qtd\nA1|10\n")
financeiro = io.StringIO("conta\tvalor\n101\t300\n")

# [2] O código de leitura é igual. Só o nome muda
print(list(csv.reader(estoque, dialect="estoque")))
print(list(csv.reader(financeiro, dialect="financeiro")))
```

Saída:

```text
[['sku', 'qtd'], ['A1', '10']]
[['conta', 'valor'], ['101', '300']]
```

## 2. `csv.list_dialects`: quais nomes existem

Devolve uma lista com os nomes de todos os formatos registrados. Já vêm três prontos: `excel`, `excel-tab` e `unix`.

**Sintaxe:**

```python
csv.list_dialects()
```

### Aplicação 1: Ver os formatos que já vêm no Python

```python
import csv

# [1] Os três dialetos de fábrica
print(csv.list_dialects())
```

Saída:

```text
['excel', 'excel-tab', 'unix']
```

### Aplicação 2: Conferir se um registro deu certo

```python
import csv

csv.register_dialect("brasil", delimiter=";")

# [1] O nome novo aparece no fim da lista
print("brasil" in csv.list_dialects())
```

Saída:

```text
True
```

## 3. `csv.get_dialect`: consultar um formato

Devolve o formato registrado com aquele nome, para você ler os parâmetros dele. O objeto devolvido é **imutável**: dá para ler, mas não alterar. Se o nome não existir, lança `csv.Error`.

**Sintaxe:**

```python
csv.get_dialect(nome)
```

### Aplicação 1: Descobrir o separador de um formato

```python
import csv

# [1] Pega o dialeto pelo nome e lê os atributos
excel = csv.get_dialect("excel")
print(repr(excel.delimiter), repr(excel.quotechar), repr(excel.lineterminator))
```

Saída:

```text
',' '"' '\r\n'
```

### Aplicação 2: Nome que não existe

```python
import csv

# [1] Nome nunca registrado: csv.Error
try:
    csv.get_dialect("planilha_do_chefe")
except csv.Error as erro:
    print("ERRO:", erro)
```

Saída:

```text
ERRO: unknown dialect
```

## 4. `csv.unregister_dialect`: remover um formato

Apaga um nome do registro. Se o nome não existir, lança `csv.Error`.

**Sintaxe:**

```python
csv.unregister_dialect(nome)
```

### Aplicação 1: Remover um formato temporário

```python
import csv

csv.register_dialect("temporario", delimiter="#")
print("temporario" in csv.list_dialects())

# [1] Depois de usar, remove
csv.unregister_dialect("temporario")
print("temporario" in csv.list_dialects())
```

Saída:

```text
True
False
```

### Aplicação 2: Remover duas vezes

```python
import csv

csv.register_dialect("teste", delimiter="#")
csv.unregister_dialect("teste")

# [1] Na segunda vez, o nome já não existe
try:
    csv.unregister_dialect("teste")
except csv.Error as erro:
    print("ERRO:", erro)
```

Saída:

```text
ERRO: unknown dialect
```

## 5. `csv.field_size_limit`: tamanho máximo de um campo

Sem argumento, devolve o maior tamanho que um único campo pode ter ao ler. Com argumento, troca esse limite e devolve o antigo. Um campo maior que o limite lança `csv.Error`. O limite protege a memória contra arquivos malformados.

**Sintaxe:**

```python
csv.field_size_limit()          # consulta
csv.field_size_limit(novo)      # altera
```

### Aplicação 1: Consultar o limite atual

```python
import csv

# [1] O padrão é 131072 caracteres por campo
print(csv.field_size_limit())
```

Saída:

```text
131072
```

### Aplicação 2: Um campo grande demais

```python
import csv
import io

# [1] Limite pequeno só para provocar o erro. Guarda o antigo para restaurar
antigo = csv.field_size_limit(10)

try:
    list(csv.reader(io.StringIO("curto,um_campo_bem_maior_que_dez\n")))
except csv.Error as erro:
    print("ERRO:", erro)
finally:
    # [2] Volta ao limite original, para não afetar o resto do programa
    csv.field_size_limit(antigo)
```

Saída:

```text
ERRO: field larger than field limit (10)
```

## 6. Dialetos prontos: `excel`, `excel_tab` e `unix_dialect`

Classes com formatos já definidos. `excel` é o padrão: vírgula, aspas duplas e fim de linha `\r\n`. `excel-tab` troca a vírgula por TAB. `unix` usa `\n` e coloca aspas em **todos** os campos.

**Sintaxe:**

```python
csv.writer(arquivo, dialect='excel')      # padrão
csv.writer(arquivo, dialect='excel-tab')
csv.writer(arquivo, dialect='unix')
```

### Aplicação 1: O mesmo dado nos três formatos

```python
import csv
import io

dados = [["nome", "cidade"], ["Ana", "São Paulo"]]

for nome in ["excel", "excel-tab", "unix"]:
    saida = io.StringIO()
    csv.writer(saida, dialect=nome).writerows(dados)
    # [1] repr mostra os caracteres invisíveis: \t, \r e \n
    print(nome, repr(saida.getvalue()))
```

Saída:

```text
excel 'nome,cidade\r\nAna,São Paulo\r\n'
excel-tab 'nome\tcidade\r\nAna\tSão Paulo\r\n'
unix '"nome","cidade"\n"Ana","São Paulo"\n'
```

### Aplicação 2: Ler um arquivo separado por TAB

```python
import csv
import io

# [1] Arquivo copiado de uma planilha costuma vir separado por TAB
arquivo = io.StringIO("nome\tnota\nAna\t9\n")

for linha in csv.DictReader(arquivo, dialect="excel-tab"):
    print(linha)
```

Saída:

```text
{'nome': 'Ana', 'nota': '9'}
```

## 7. Parâmetros de formatação: `delimiter`, `quotechar`, `skipinitialspace` e `lineterminator`

Cada parâmetro pode ser passado direto ao `reader` ou ao `writer`, sem registrar um dialeto.

| Parâmetro | Faz | Padrão |
|---|---|---|
| `delimiter` | Caractere que separa os campos | `','` |
| `quotechar` | Caractere que envolve campos com caracteres especiais | `'"'` |
| `skipinitialspace` | Ignora espaços logo depois do separador | `False` |
| `lineterminator` | Fim de cada linha **escrita**. O leitor sempre aceita `\r` ou `\n` | `'\r\n'` |

**Sintaxe:**

```python
csv.reader(arquivo, delimiter=';', skipinitialspace=True)
csv.writer(arquivo, lineterminator='\n')
```

### Aplicação 1: Arquivo com espaço depois da vírgula

```python
import csv
import io

texto = "nome, cidade\nAna, Recife\n"

# [1] Sem skipinitialspace, o espaço vira parte do valor
print(list(csv.reader(io.StringIO(texto))))

# [2] Com skipinitialspace=True, ele some
print(list(csv.reader(io.StringIO(texto), skipinitialspace=True)))
```

Saída:

```text
[['nome', ' cidade'], ['Ana', ' Recife']]
[['nome', 'cidade'], ['Ana', 'Recife']]
```

### Aplicação 2: Vírgula dentro do valor

```python
import csv
import io

saida = io.StringIO()
writer = csv.writer(saida, lineterminator="\n")

# [1] O endereço tem vírgula, igual ao separador: o writer põe aspas sozinho
writer.writerow(["Ana", "Rua A, 10"])
print(saida.getvalue(), end="")

# [2] Ao ler de volta, as aspas são retiradas e a vírgula continua no valor
print(next(csv.reader(io.StringIO(saida.getvalue()))))
```

Saída:

```text
Ana,"Rua A, 10"
['Ana', 'Rua A, 10']
```

## 8. Aspas dentro do valor: `doublequote` e `escapechar`

Quando o próprio valor tem o caractere de aspas, ele precisa ser protegido. Com `doublequote=True`, o padrão, a aspa é **dobrada**: `"` vira `""`. Com `doublequote=False`, ela recebe o `escapechar` antes. `escapechar` também serve, com `QUOTE_NONE`, para proteger o separador.

**Sintaxe:**

```python
csv.writer(arquivo, doublequote=False, escapechar='\\')
```

### Aplicação 1: A aspa dobrada, que é o padrão

```python
import csv
import io

saida = io.StringIO()
# [1] O valor contém aspas
csv.writer(saida, lineterminator="\n").writerow(['Ele disse "oi"'])
print(saida.getvalue(), end="")

# [2] Lendo de volta, o valor original reaparece
print(next(csv.reader(io.StringIO(saida.getvalue()))))
```

Saída:

```text
"Ele disse ""oi"""
['Ele disse "oi"']
```

### Aplicação 2: Barra invertida no lugar da aspa dobrada

```python
import csv
import io

saida = io.StringIO()
# [1] doublequote=False exige um escapechar
writer = csv.writer(saida, doublequote=False, escapechar="\\", lineterminator="\n")
writer.writerow(['Ele disse "oi"'])
print(saida.getvalue(), end="")

# [2] Sem escapechar, a mesma escrita lança csv.Error
try:
    csv.writer(io.StringIO(), doublequote=False).writerow(['Ele disse "oi"'])
except csv.Error as erro:
    print("ERRO:", erro)
```

Saída:

```text
Ele disse \"oi\"
ERRO: need to escape, but no escapechar set
```

## 9. Constantes de `quoting`: quando colocar aspas

Definem quando o `writer` coloca aspas, e como o `reader` as trata. `QUOTE_MINIMAL`, o padrão, já aparece no Conteúdo do dia 03.

| Constante | No `writer` | No `reader` |
|---|---|---|
| `QUOTE_ALL` | Aspas em **todos** os campos | — |
| `QUOTE_NONNUMERIC` | Aspas em todos os campos **não numéricos** | Converte os campos sem aspas em `float` |
| `QUOTE_NONE` | **Nunca** põe aspas. Usa `escapechar` no lugar. Sem ele, lança `csv.Error` | Não trata aspas de forma especial |

**Sintaxe:**

```python
csv.writer(arquivo, quoting=csv.QUOTE_ALL)
```

### Aplicação 1: Comparar a escrita das três

```python
import csv
import io

linha = ["Ana", 9.5, "Rua A, 10"]

for nome in ["QUOTE_ALL", "QUOTE_NONNUMERIC", "QUOTE_NONE"]:
    saida = io.StringIO()
    # [1] getattr busca a constante pelo nome, para repetir o teste no for
    modo = getattr(csv, nome)
    csv.writer(saida, quoting=modo, escapechar="\\", lineterminator="\n").writerow(linha)
    print(nome, saida.getvalue(), end="")
```

Saída:

```text
QUOTE_ALL "Ana","9.5","Rua A, 10"
QUOTE_NONNUMERIC "Ana",9.5,"Rua A, 10"
QUOTE_NONE Ana,9.5,Rua A\, 10
```

### Aplicação 2: Ler números já como número

```python
import csv
import io

# [1] Texto com aspas e número sem aspas
arquivo = io.StringIO('"Ana",9.5\n"Bia",7\n')

for nome, nota in csv.reader(arquivo, quoting=csv.QUOTE_NONNUMERIC):
    # [2] A nota já chega como float, sem precisar de float(nota)
    print(nome, nota, type(nota).__name__)
```

Saída:

```text
Ana 9.5 float
Bia 7.0 float
```

`QUOTE_ALL` pôs aspas até no número `9.5`. `QUOTE_NONE` não usou aspas e protegeu a vírgula do endereço com `\`.

## 10. `strict` e a exceção `csv.Error`

`csv.Error` é o erro que o módulo lança quando algo dá errado. Por padrão, o leitor é tolerante com entrada malformada. Com `strict=True`, ele lança `csv.Error` em vez de tentar adivinhar.

**Sintaxe:**

```python
csv.reader(arquivo, strict=True)

except csv.Error as erro:
```

### Aplicação 1: Aspas mal fechadas, com e sem `strict`

```python
import csv
import io

texto = 'nome,obs\nAna,"texto "quebrado" aqui"\n'

# [1] Tolerante: lê do jeito que der
print(list(csv.reader(io.StringIO(texto))))

# [2] Estrito: recusa a linha malformada
try:
    print(list(csv.reader(io.StringIO(texto), strict=True)))
except csv.Error as erro:
    print("ERRO:", erro)
```

Saída:

```text
[['nome', 'obs'], ['Ana', 'texto quebrado" aqui"']]
ERRO: ',' expected after '"'
```

### Aplicação 2: Relatar em qual linha deu erro

```python
import csv
import io

# [1] Exemplo da documentação, adaptado: o erro mostra a linha
arquivo = io.StringIO('a,b\n1,2\n3,"4\n')
reader = csv.reader(arquivo, strict=True)
try:
    for linha in reader:
        print(linha)
except csv.Error as erro:
    print(f"linha {reader.line_num}: {erro}")
```

Saída:

```text
['a', 'b']
['1', '2']
linha 3: unexpected end of data
```

Repare na primeira saída: sem `strict`, o leitor **não avisou** nada e devolveu um valor estranho. Em teste, isso é perigoso: o dado errado passa calado.

## 11. `csv.Sniffer`: descobrir o formato sozinho

Analisa um pedaço do arquivo e tenta **adivinhar** o formato. `sniff` devolve um dialeto com o separador e as aspas encontrados. `has_header` devolve `True` se a primeira linha parece um cabeçalho. A documentação avisa: é uma estimativa e pode errar.

**Sintaxe:**

```python
csv.Sniffer().sniff(amostra, delimiters=None)
csv.Sniffer().has_header(amostra)
```

### Aplicação 1: Ler um arquivo sem saber o separador

```python
import csv
import io

arquivo = io.StringIO("nome;idade\nAna;20\nBia;31\n")

# [1] Lê uma amostra e descobre o formato
amostra = arquivo.read(1024)
dialeto = csv.Sniffer().sniff(amostra)
print("separador:", repr(dialeto.delimiter))

# [2] seek(0) volta ao começo, porque o read andou até o fim
arquivo.seek(0)
for linha in csv.reader(arquivo, dialeto):
    print(linha)
```

Saída:

```text
separador: ';'
['nome', 'idade']
['Ana', '20']
['Bia', '31']
```

### Aplicação 2: Decidir se a primeira linha é cabeçalho

```python
import csv

com_cabecalho = "nome,idade\nAna,20\nBia,31\n"
sem_cabecalho = "Ana,20\nBia,31\nCaio,44\n"

sniffer = csv.Sniffer()
# [1] A coluna idade é numérica abaixo da primeira linha, mas não nela: parece cabeçalho
print(sniffer.has_header(com_cabecalho))
print(sniffer.has_header(sem_cabecalho))
```

Saída:

```text
True
False
```

## 12. Objetos reader: `next()`, `line_num` e `dialect`

O objeto devolvido por `csv.reader` ou `DictReader` é um **iterador**: `next(reader)` lê **uma** linha por vez. `line_num` conta as linhas **do arquivo** lidas até agora. `dialect` mostra o formato em uso.

**Sintaxe:**

```python
next(reader)
reader.line_num
reader.dialect
```

### Aplicação 1: Pular o cabeçalho com `next`

```python
import csv
import io

arquivo = io.StringIO("nome,nota\nAna,9\nBia,7\n")
reader = csv.reader(arquivo)

# [1] next lê só a primeira linha. O for continua da segunda
cabecalho = next(reader)
print("cabeçalho:", cabecalho)

for nome, nota in reader:
    print(nome, int(nota))
```

Saída:

```text
cabeçalho: ['nome', 'nota']
Ana 9
Bia 7
```

### Aplicação 2: `line_num` conta linhas do arquivo, não registros

```python
import csv
import io

# [1] O segundo registro ocupa duas linhas do arquivo, por causa da quebra entre aspas
arquivo = io.StringIO('id,texto\n1,"linha única"\n2,"duas\nlinhas"\n')
reader = csv.reader(arquivo)

for registro in reader:
    print(reader.line_num, registro)
```

Saída:

```text
1 ['id', 'texto']
2 ['1', 'linha única']
4 ['2', 'duas\nlinhas']
```

O segundo registro aparece com `line_num` **4**, e não 3, porque ocupa as linhas 3 e 4 do arquivo.

## 13. `DictReader.fieldnames`: os nomes das colunas

Atributo com a lista dos nomes de campo. Sem `fieldnames` no construtor, ele é preenchido quando é acessado pela primeira vez, lendo a primeira linha do arquivo.

**Sintaxe:**

```python
reader = csv.DictReader(arquivo)
reader.fieldnames
```

### Aplicação 1: Ver as colunas antes de ler os dados

```python
import csv
import io

reader = csv.DictReader(io.StringIO("id,nome,email\n1,Ana,ana@x.com\n"))

# [1] Acessar fieldnames já lê o cabeçalho
print(reader.fieldnames)
```

Saída:

```text
['id', 'nome', 'email']
```

### Aplicação 2: Conferir se o arquivo tem as colunas obrigatórias

```python
import csv
import io

OBRIGATORIAS = {"id", "nome", "email"}
reader = csv.DictReader(io.StringIO("id,nome\n1,Ana\n"))

# [1] Diferença de conjuntos: o que é obrigatório e não veio
faltando = OBRIGATORIAS - set(reader.fieldnames)
if faltando:
    print("Colunas faltando:", sorted(faltando))
```

Saída:

```text
Colunas faltando: ['email']
```

## 14. Objetos writer: `writerows`, `dialect` e o valor de retorno

`writerows` escreve **várias** linhas de uma vez, a partir de uma lista de linhas. `writerow` e `writeheader` devolvem o retorno do `write` do arquivo, que é o número de caracteres escritos. O `writer` também tem o atributo `dialect`.

Dois detalhes da escrita: `None` é gravado como **texto vazio**, e outros tipos passam por `str()` antes.

**Sintaxe:**

```python
writer.writerows(lista_de_linhas)
writer.dialect
```

### Aplicação 1: Gravar uma lista inteira de uma vez

```python
import csv
import io

alunos = [["nome", "nota"], ["Ana", 9], ["Bia", None]]

saida = io.StringIO()
writer = csv.writer(saida, lineterminator="\n")

# [1] Uma chamada só para todas as linhas
writer.writerows(alunos)

# [2] O 9 virou "9", e o None virou texto vazio
print(saida.getvalue(), end="")
```

Saída:

```text
nome,nota
Ana,9
Bia,
```

### Aplicação 2: `writerows` com `DictWriter` e o valor de retorno

```python
import csv
import io

saida = io.StringIO()
writer = csv.DictWriter(saida, fieldnames=["sku", "qtd"], lineterminator="\n")

# [1] writeheader devolve quantos caracteres escreveu
print("caracteres do cabeçalho:", writer.writeheader())

writer.writerows([{"sku": "A1", "qtd": 10}, {"sku": "B2", "qtd": 0}])
print(saida.getvalue(), end="")
```

Saída:

```text
caracteres do cabeçalho: 8
sku,qtd
A1,10
B2,0
```

O cabeçalho `sku,qtd` mais a quebra de linha somam **8** caracteres.

## 15. `encoding` no `open`

A documentação nova diz que o `open` usa **UTF-8** por padrão, mas isso só vale a partir do Python 3.15. **No 3.10, no Windows, o padrão é a codificação do sistema** (normalmente `cp1252`). Por isso, informe sempre o `encoding`. Um arquivo salvo pelo Excel antigo costuma vir em `latin-1` ou `cp1252`. Ler com o `encoding` errado deixa os acentos estranhos ou lança `UnicodeDecodeError`.

**Sintaxe:**

```python
open('arquivo.csv', newline='', encoding='latin-1')
```

### Aplicação 1: Gravar e ler em `latin-1`

```python
import csv
from pathlib import Path

caminho = Path("clientes_latin1.csv")

# [1] Grava com acentos em latin-1
with open(caminho, "w", newline="", encoding="latin-1") as arquivo:
    csv.writer(arquivo).writerows([["nome"], ["João"], ["Conceição"]])

# [2] Lê com o mesmo encoding: os acentos voltam certos
with open(caminho, newline="", encoding="latin-1") as arquivo:
    print(list(csv.reader(arquivo)))
```

Saída:

```text
[['nome'], ['João'], ['Conceição']]
```

### Aplicação 2: O erro de abrir com o `encoding` errado

```python
import csv
from pathlib import Path

caminho = Path("clientes_latin1.csv")
with open(caminho, "w", newline="", encoding="latin-1") as arquivo:
    csv.writer(arquivo).writerows([["nome"], ["João"]])

# [1] Tentar ler latin-1 como UTF-8
try:
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        print(list(csv.reader(arquivo)))
except UnicodeDecodeError as erro:
    print("ERRO:", type(erro).__name__)
```

Saída:

```text
ERRO: UnicodeDecodeError
```

## 16. Ler CSV de uma string ou de uma lista

O módulo não tem função própria para ler um texto, mas o `reader` aceita **qualquer iterável de strings**, como uma lista. Com `splitlines()`, um texto vira lista de linhas.

**Sintaxe:**

```python
csv.reader(['one,two,three'])
```

### Aplicação 1: Uma linha só, como no exemplo oficial

```python
import csv

# [1] Uma lista com uma string já é um "arquivo" de uma linha
for linha in csv.reader(["one,two,three"]):
    print(linha)
```

Saída:

```text
['one', 'two', 'three']
```

### Aplicação 2: Um texto vindo de uma API

```python
import csv

# [1] O corpo de uma resposta, já como texto
corpo = "id,status\n1,ok\n2,falhou\n"

# [2] splitlines quebra em linhas, e o DictReader lê a lista
for linha in csv.DictReader(corpo.splitlines()):
    print(linha["id"], linha["status"])
```

Saída:

```text
1 ok
2 falhou
```

---

## Resumo: qual usar quando

| Preciso... | Uso |
|---|---|
| Reaproveitar um formato em vários lugares | `register_dialect` |
| Ler um arquivo cujo separador não conheço | `Sniffer().sniff` |
| Pular o cabeçalho de um `reader` comum | `next(reader)` |
| Dizer em que linha um arquivo está quebrado | `strict=True` e `reader.line_num` |
| Conferir as colunas antes de processar | `DictReader.fieldnames` |
| Ler números já como `float` | `quoting=csv.QUOTE_NONNUMERIC` |
| Gravar uma lista inteira | `writerows` |
| Ler um arquivo do Excel antigo | `encoding="latin-1"` ou `"cp1252"` no `open` |
