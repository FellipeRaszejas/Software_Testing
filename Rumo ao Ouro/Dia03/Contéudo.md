# Leitura e escrita de arquivos CSV

**Foco:** `DictReader`

Fonte: [documentação oficial do módulo `csv`](https://docs.python.org/pt-br/3/library/csv.html). Os exemplos estão em `scripts\`, e os prints são da execução no meu PyCharm, com Python 3.10.

## Sumário

1. [O módulo csv](#1-o-módulo-csv)
2. [Reader](#2-reader)
3. [Writer](#3-writer)
4. [Semelhanças e diferenças](#4-semelhanças-e-diferenças)
5. [Hora do foco: DictReader](#5-hora-do-foco-dictreader)
6. [DictWriter](#6-dictwriter)
7. [Campos a mais e a menos](#7-campos-a-mais-e-a-menos)
8. [Para os testes](#8-para-os-testes)

---

## 1. O módulo csv

O módulo `csv` implementa classes para ler e gravar dados tabulares no formato CSV, permitindo que os programas "digam": escreva esses dados no formato preferido pelo Excel, ou leia os dados desse arquivo gerado pelo Excel, sem conhecer os detalhes de forma exata do formato CSV do Excel.

> **Iterável:** aquilo que pode ser iterado, ou seja, repetido, refeito ou percorrido passo a passo.

## 2. Reader

**Reader** = retorna um objeto leitor que irá iterar sobre as linhas no `csvfile` fornecido. Um `csvfile` deve ser um iterável de strings, similar a listas e arquivos.

- Se o `csvfile` for um objeto **arquivo**, deverá ser aberto com `newline=''`. // Um objeto arquivo é o que o open() devolve
- **Extra:** parâmetro adicional chamado `dialect`, usado para definir um conjunto de parâmetros específicos para um dialeto CSV específico.

**Exemplo** (`scripts\02_reader_ler_csv.py`):

```python
import csv
with open('eggs.csv', newline='') as csvfile:
    spamreader = csv.reader(csvfile, delimiter=' ', quotechar='|')
    for row in spamreader:
        print(', '.join(row))
```

Saída:

```text
Spam, Spam, Spam, Spam, Spam, Baked Beans
Spam, Lovely Spam, Wonderful Spam
```

Sendo que `eggs.csv` contém:

```text
Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|
```

![Reader lendo o eggs.csv](prints/03_CERTO_reader_le_o_eggs_csv.jpg)

## 3. Writer

**Writer** = retorna um objeto de escrita, responsável por converter os dados do usuário em strings delimitadas no objeto arquivo ou similar.

- `csvfile` pode ser qualquer objeto com um método `write`. Se um `csvfile` for um objeto arquivo, ele deve ser aberto com `newline=''`.
- Pode ser definido um parâmetro opcional `dialect`, usado para definir um conjunto de parâmetros específicos para um dialeto CSV.
- Pode ser uma instância de uma subclasse da classe `Dialect` ou uma das strings retornadas pela função `list_dialects`.
- Outros argumentos opcionais podem ser dados para substituir parâmetros de formatação individuais no dialeto atual.

**Um pequeno exemplo de uso** (`scripts\01_writer_escrever_csv.py`):

```python
import csv
with open('eggs.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=' ',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    spamwriter.writerow(['Spam'] * 5 + ['Baked Beans'])
    spamwriter.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])
```

O que escreve `eggs.csv` contendo:

```text
Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|
```

![Writer executado cria o eggs.csv](prints/01_CERTO_writer_executado_cria_eggs_csv.jpg)

![Conteúdo gravado no eggs.csv](prints/02_CERTO_conteudo_gravado_no_eggs_csv.jpg)

**Por que `|Baked Beans|` tem barras?** O separador é o espaço, e `Baked Beans` tem um espaço no meio. Sem proteção, o leitor acharia que são duas colunas. O `quotechar='|'` envolve esse valor, e o `QUOTE_MINIMAL` faz isso **só** nos valores que precisam.

**Por que `newline=''`?** O módulo `csv` cuida sozinho das quebras de linha. Sem `newline=''`, no Windows aparece uma linha em branco entre as linhas gravadas.

## 4. Semelhanças e diferenças

**Semelhanças:**

- Os dois vêm do módulo `csv` e trabalham com um objeto arquivo aberto com `newline=''`.
- Os dois aceitam `dialect` e os mesmos parâmetros de formatação, como `delimiter` e `quotechar`.
- Para ler o que o writer escreveu, o reader precisa usar a **mesma** formatação.

| | `reader` | `writer` | `DictReader` | `DictWriter` |
|---|---|---|---|---|
| Direção | Lê | Escreve | Lê | Escreve |
| Cada linha é | `list` de `str` | `list` | `dict` | `dict` |
| Modo do `open` | `'r'` (padrão) | `'w'` | `'r'` | `'w'` |
| Acesso ao valor | Pela posição: `row[0]` | — | Pelo nome: `row['first_name']` | — |
| `fieldnames` | Não tem | Não tem | **Opcional** | **Obrigatório** |
| Método principal | `for row in ...` | `writerow` | `for row in ...` | `writeheader` e `writerow` |

## 5. Hora do foco: DictReader

**DictReader** = cria um objeto que funciona como um leitor comum, mas mapeia as informações de cada linha para um `dict`, cujas chaves são fornecidas pelo parâmetro opcional `fieldnames`.

- `fieldnames` = sequência.
- Se ele for omitido, os valores da primeira linha do arquivo serão usados como nomes de campo e serão omitidos dos resultados. Por outro lado, se for fornecido, eles serão usados, e a primeira linha será incluída nos resultados.
- Independentemente de como os nomes de campo são determinados, o dicionário preserva sua ordem original.
- Se uma linha tiver mais campos que nomes de campo, os dados restantes serão colocados em uma lista e armazenados com o nome de campo especificado por `restkey` (padrão = `None`).
- Se uma linha que não estiver em branco tiver menos campos que nomes de campo, os valores ausentes serão preenchidos com o valor de `restval`.

> **NOTA:** todos os outros argumentos nomeados ou opcionais são passados para a instância subjacente de `reader`.

**Um pequeno exemplo de uso** (`scripts\03_dictreader_ler_como_dict.py`):

```python
import csv
with open('names.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row['first_name'], row['last_name'])
```

Saída:

```text
Eric Idle
John Cleese
```

```python
print(row)
```

```text
{'first_name': 'John', 'last_name': 'Cleese'}
```

Sendo que `names.csv` contém:

```text
first_name,last_name
Eric,Idle
John,Cleese
```

![DictReader lendo o names.csv como dict](prints/04_CERTO_dictreader_le_names_csv_como_dict.jpg)

## 6. DictWriter

**DictWriter** = cria um objeto que funciona como um de escrita comum, mas mapeia dicionários nas linhas de saída. O parâmetro `fieldnames` é uma sequência de chaves que identificam a ordem na qual os valores do dicionário passados para o método `writerow` são escritos no arquivo.

- O parâmetro opcional `restval` especifica o valor a ser escrito se o dicionário estiver com falta de uma chave em `fieldnames`.
- Se o dicionário passado para o método `writerow` contiver uma chave não encontrada em `fieldnames`, o parâmetro opcional `extrasaction` indica qual ação executar:
  - `'raise'`, o valor padrão: um `ValueError` é lançado.
  - `'ignore'`: os valores extras do dicionário são ignorados.
- Quaisquer outros argumentos nomeados ou opcionais são passados para a instância subjacente de `writer`.

Diferentemente da classe `DictReader`, o parâmetro `fieldnames` da classe `DictWriter` **não é opcional**.

Se o argumento passado para `fieldnames` for um iterador, ele será convertido para uma `list`.

**Um pequeno exemplo de uso** (`scripts\04_dictwriter_escrever_de_dict.py`):

```python
import csv

with open('names.csv', 'w', newline='') as csvfile:
    fieldnames = ['first_name', 'last_name']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({'first_name': 'Baked', 'last_name': 'Beans'})
    writer.writerow({'first_name': 'Lovely', 'last_name': 'Spam'})
    writer.writerow({'first_name': 'Wonderful', 'last_name': 'Spam'})
```

O que escreve `names.csv` contendo:

```text
first_name,last_name
Baked,Beans
Lovely,Spam
Wonderful,Spam
```

No script, o arquivo de saída se chama `names_saida.csv`, para não apagar o `names.csv` usado pelo `DictReader`.

![DictWriter gravando o names_saida.csv](prints/05_CERTO_dictwriter_grava_names_saida_csv.jpg)

## 7. Campos a mais e a menos

Demonstração de `restkey`, `restval` e `extrasaction` (`scripts\05_restkey_restval_extrasaction.py`), com este `campos_irregulares.csv`:

```text
nome,idade
Ana,20,extra1,extra2
Bia
```

| Situação | Parâmetro | Resultado |
|---|---|---|
| Linha com campos **a mais** | `restkey="sobras"` | `{'nome': 'Ana', 'idade': '20', 'sobras': ['extra1', 'extra2']}` |
| Linha com campos **a menos** | `restval="SEM VALOR"` | `{'nome': 'Bia', 'idade': 'SEM VALOR'}` |
| `writerow` com chave fora de `fieldnames` | `extrasaction` padrão | `ValueError: dict contains fields not in fieldnames: 'idade'` |
| A mesma coisa | `extrasaction="ignore"` | Grava só o `nome`, sem erro |

![Campos a mais e a menos, com o erro do extrasaction](prints/06_ERRADO_e_CERTO_restkey_restval_extrasaction.jpg)

## 8. Para os testes

- **Todo valor lido do CSV é `str`.** No print acima, a idade veio `'20'`, entre aspas. Para comparar com número, converta: `int(row['idade'])`. Um `assert row['idade'] == 20` falharia.
- **Caminho relativo depende de onde o programa roda.** `open('names.csv')` procura o arquivo na pasta de trabalho. No PyCharm, ela é a pasta do script. Rodando de outra pasta pelo terminal, dá `FileNotFoundError`. Para não depender disso, use `Path(__file__).parent / 'names.csv'`.
- **Na prova**, `test/data/csv` guarda os dados de teste em CSV. É assim que um teste recebe muitos casos de um arquivo: cada linha do `DictReader` vira um caso.
- **No PyCharm**, um `.csv` abre na aba **Data**, como tabela. Para ver o texto real do arquivo, use a aba **Text**. Com separador que não é vírgula, como no `eggs.csv`, a aba Data mostra as colunas erradas.
