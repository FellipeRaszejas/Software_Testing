# Convertendo Datas com strftime e strptime

Este guia mostra como converter datas em texto e texto em datas, usando os métodos `strftime` e `strptime` do módulo `datetime`. Ele cobre os códigos de formato e o quanto o `strptime` é rigoroso ou tolerante. Também trata das diferenças entre sistemas operacionais e de como validar a entrada do usuário com segurança. A visão geral do módulo está no guia [Datas e Horas](datas-e-horas.md).

## Sumário

1. [Direção de cada método](#1-direção-de-cada-método)
2. [strftime: data → texto](#2-strftime-data--texto)
3. [strptime: texto → data](#3-strptime-texto--data)
4. [Tabela de códigos de formato](#4-tabela-de-códigos-de-formato)
5. [Quando a conversão falha](#5-quando-a-conversão-falha)
6. [Armadilhas](#6-armadilhas)
7. [ISO 8601: quando não usar strptime](#7-iso-8601-quando-não-usar-strptime)
8. [Validação de entrada em testes](#8-validação-de-entrada-em-testes)
9. [Comparação com Java](#9-comparação-com-java)
10. [Tabela-resumo](#10-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13, em Linux. Os pontos que dependem do sistema operacional estão indicados.

---

## 1. Direção de cada método

| Método | Direção | Chamado em | Devolve | Para memorizar |
|---|---|---|---|---|
| `strftime(formato)` | data → texto | Um objeto: `data.strftime(...)` | `str` | **f** de *format*: formatar para **exibir** |
| `strptime(texto, formato)` | texto → data | A classe: `datetime.strptime(...)` | `datetime` | **p** de *parse*: interpretar o que **chegou** |

**Exemplo cotidiano:** um formulário de cadastro. O usuário digita "05/07/2023" num campo de texto, e o sistema precisa transformar esse texto numa data de verdade para calcular a idade (`strptime`). Depois, o sistema mostra a data numa tela ou num comprovante, de novo como texto (`strftime`).

```text
  "05/07/2023"  ──strptime──►  datetime(2023, 7, 5)  ──strftime──►  "05/07/2023"
    (entrada)                  (cálculos, comparações)               (exibição)
```

O **formato** (ou máscara) é um texto com **códigos** que começam com `%` (`%d`, `%m`, `%Y`...) e **literais**, que são os caracteres copiados como estão (`/`, `-`, `:`, espaço, letras).

---

## 2. strftime: data → texto

```python
from datetime import date, datetime

momento = datetime(2023, 7, 5, 14, 3, 9)

assert momento.strftime("%d/%m/%Y") == "05/07/2023"
assert momento.strftime("%d/%m/%Y %H:%M") == "05/07/2023 14:03"
assert momento.strftime("%Y-%m-%d") == "2023-07-05"
assert momento.strftime("%H:%M:%S") == "14:03:09"
assert momento.strftime("Relatório_%Y%m%d.csv") == "Relatório_20230705.csv"  # nome de arquivo
assert date(2023, 7, 5).strftime("%d/%m/%Y") == "05/07/2023"                  # date também tem
```

Pontos importantes:

| Ponto | Detalhe |
|---|---|
| Zeros à esquerda | `%d`, `%m`, `%H`, `%M` e `%S` sempre saem com 2 dígitos: `5` vira `05` |
| Literais | Tudo que não é código vai para o texto como está: `"Relatório_%Y%m%d.csv"` |
| `date` | Também tem `strftime`. Códigos de horário (`%H`, `%M`) saem como `00` |
| Sinal de `%` no texto | Use `%%`: `strftime("100%%")` → `"100%"` |

### 2.1 Atalho com f-string

Os mesmos códigos funcionam dentro de uma f-string, depois de `:`:

```python
momento = datetime(2023, 7, 5, 14, 3, 9)

assert f"{momento:%d/%m/%Y}" == "05/07/2023"
assert f"Emitido em {momento:%d/%m/%Y às %H:%M}" == "Emitido em 05/07/2023 às 14:03"
assert format(momento, "%H:%M") == "14:03"
```

---

## 3. strptime: texto → data

```python
from datetime import datetime

convertida = datetime.strptime("05/07/2023 14:03", "%d/%m/%Y %H:%M")
assert convertida == datetime(2023, 7, 5, 14, 3)
assert type(convertida) is datetime   # sempre devolve datetime, nunca date

# Só a data: converta e use .date()
assert datetime.strptime("05/07/2023", "%d/%m/%Y").date().isoformat() == "2023-07-05"

# Só o horário: a data vira 01/01/1900
apenas_hora = datetime.strptime("14:03", "%H:%M")
assert apenas_hora == datetime(1900, 1, 1, 14, 3)
assert apenas_hora.time().isoformat() == "14:03:00"   # use .time()
```

| O que falta no texto | Valor que o `strptime` preenche |
|---|---|
| Ano | 1900 |
| Mês / dia | 1 |
| Hora / minuto / segundo | 0 |
| Fuso | Nenhum: devolve um `datetime` sem fuso (*naive*) |

### 3.1 Ida e volta (*round-trip*)

Formatar e depois interpretar com **a mesma máscara** devolve o valor original, desde que a máscara contenha todas as partes do valor:

```python
MASCARA = "%d/%m/%Y %H:%M"
original = datetime(2023, 7, 5, 14, 3)

assert datetime.strptime(original.strftime(MASCARA), MASCARA) == original

# A máscara sem segundos perde os segundos na volta
com_segundos = datetime(2023, 7, 5, 14, 3, 9)
assert datetime.strptime(com_segundos.strftime(MASCARA), MASCARA) == com_segundos.replace(second=0)
```

---

## 4. Tabela de códigos de formato

Exemplos com `datetime(2023, 7, 5, 14, 3, 9, 123456)`, uma quarta-feira:

### 4.1 Data

| Código | Significado | Exemplo |
|---|---|---|
| `%d` | Dia do mês, 2 dígitos | `05` |
| `%m` | Mês, 2 dígitos | `07` |
| `%Y` | Ano com 4 dígitos | `2023` |
| `%y` | Ano com 2 dígitos | `23` |
| `%j` | Dia do ano (001 a 366) | `186` |

### 4.2 Horário

| Código | Significado | Exemplo |
|---|---|---|
| `%H` | Hora de 00 a 23 | `14` |
| `%I` | Hora de 01 a 12 (usar com `%p`) | `02` |
| `%p` | AM/PM (**depende do locale**) | `PM` |
| `%M` | Minuto | `03` |
| `%S` | Segundo | `09` |
| `%f` | Microssegundo, 6 dígitos | `123456` |
| `%z` | Deslocamento do fuso | `-0300` (vazio se o datetime não tiver fuso) |
| `%Z` | Nome do fuso | `UTC-03:00` (vazio se não tiver fuso) |

### 4.3 Nomes e semana

| Código | Significado | Exemplo |
|---|---|---|
| `%a` / `%A` | Dia da semana abreviado / completo (**depende do locale**) | `Wed` / `Wednesday` |
| `%b` / `%B` | Mês abreviado / completo (**depende do locale**) | `Jul` / `July` |
| `%w` | Dia da semana, 0 = domingo | `3` |
| `%u` | Dia da semana ISO, 1 = segunda | `3` |
| `%U` / `%W` | Semana do ano, começando no domingo / na segunda | `27` |
| `%V` / `%G` | Semana e ano ISO 8601 | `27` / `2023` |

### 4.4 Formatos prontos do sistema (evitar)

| Código | Exemplo no locale padrão | Problema |
|---|---|---|
| `%c` | `Wed Jul  5 14:03:09 2023` | Muda conforme o locale e o sistema |
| `%x` | `07/05/23` | Formato americano: mês/dia/ano |
| `%X` | `14:03:09` | Muda conforme o locale |

`%x` no locale padrão gera `07/05/23`, que um usuário brasileiro lê como 7 de maio. Para formatos previsíveis, escreva a máscara explicitamente (`%d/%m/%Y`).

### 4.5 Máscaras comuns

| Uso | Máscara | Resultado |
|---|---|---|
| Data brasileira | `%d/%m/%Y` | `05/07/2023` |
| Data e hora brasileira | `%d/%m/%Y %H:%M` | `05/07/2023 14:03` |
| ISO (bancos, APIs) | `%Y-%m-%d` | `2023-07-05` |
| Nome de arquivo ordenável | `%Y%m%d_%H%M%S` | `20230705_140309` |
| Log com milissegundos | `%Y-%m-%d %H:%M:%S.%f` | `2023-07-05 14:03:09.123456` |

O formato `ano-mês-dia` tem uma vantagem prática: em ordem alfabética, os textos também ficam em ordem cronológica. É por isso que ele é usado em nomes de arquivos e logs.

---

## 5. Quando a conversão falha

`strptime` lança **`ValueError`** quando o texto não corresponde à máscara ou quando a data não existe. As mensagens indicam o tipo do problema:

| Texto | Máscara | Mensagem do `ValueError` |
|---|---|---|
| `"2023-07-05"` | `%d/%m/%Y` | `time data '2023-07-05' does not match format '%d/%m/%Y'` |
| `"05/07/2023"` | `%d-%m-%Y` | `time data '05/07/2023' does not match format '%d-%m-%Y'` |
| `"05/07/23"` | `%d/%m/%Y` | `time data '05/07/23' does not match format '%d/%m/%Y'` |
| `"31/02/2023"` | `%d/%m/%Y` | `day is out of range for month` |
| `"05/07/2023 14:03 extra"` | `%d/%m/%Y %H:%M` | `unconverted data remains:  extra` |
| `" 05/07/2023"` | `%d/%m/%Y` | `time data ' 05/07/2023' does not match format '%d/%m/%Y'` |

| Tipo de falha | Significado |
|---|---|
| `does not match format` | A estrutura é diferente: separador, ordem, quantidade de dígitos do ano, espaço extra |
| `out of range` | A estrutura está certa, mas a data não existe (31/02, mês 13) |
| `unconverted data remains` | A máscara bateu com o começo do texto, mas sobrou conteúdo no fim |

```python
from datetime import datetime

try:
    datetime.strptime("31/02/2023", "%d/%m/%Y")
    raise AssertionError("deveria ter lançado ValueError")
except ValueError as erro:
    assert "out of range" in str(erro)
```

---

## 6. Armadilhas

### 6.1 strptime é tolerante com zeros à esquerda

```python
assert datetime.strptime("5/7/2023", "%d/%m/%Y") == datetime(2023, 7, 5)
assert datetime.strptime("1/1/2023", "%d/%m/%Y") == datetime(2023, 1, 1)
```

`%d` e `%m` **aceitam 1 ou 2 dígitos** na leitura, apesar de sempre **gerarem** 2 dígitos na escrita. Se o requisito exige o formato estrito `DD/MM/AAAA`, o `strptime` sozinho não basta. A seção 8 mostra como resolver.

### 6.2 Ano com 2 dígitos (`%y`)

O Python decide o século com uma regra fixa:

| Texto | Ano resultante |
|---|---|
| `00` a `68` | 2000 a 2068 |
| `69` a `99` | 1969 a 1999 |

Uma data de nascimento `"15/03/65"` vira **2065**. Para datas de nascimento ou qualquer data antiga, exija 4 dígitos (`%Y`).

### 6.3 Dia sem ano: 29/02

Como o ano padrão é 1900, que **não é bissexto**, `"29/02"` sem ano falha:

```python
datetime.strptime("29/02", "%d/%m")
# ValueError: day is out of range for month
```

No Python 3.13, essa chamada também emite um `DeprecationWarning`, avisando que esse comportamento vai mudar no Python 3.15. **Recomendação:** sempre inclua o ano no texto e na máscara.

### 6.4 Locale: nomes em outro idioma

`%a`, `%A`, `%b`, `%B` e `%p` usam a **configuração regional** (*locale*) do sistema. Num servidor ou numa pipeline de CI, o padrão costuma ser inglês: `Wed`, `July`, `PM`.

| Alternativa | Vantagem | Desvantagem |
|---|---|---|
| `locale.setlocale(locale.LC_TIME, "pt_BR.UTF-8")` | Usa os nomes do sistema | Altera o programa inteiro. O nome do locale muda entre sistemas (no Windows é diferente), e ele pode não estar instalado |
| Tupla própria indexada por `weekday()` / `month` | Previsível em qualquer ambiente | Os nomes precisam ser escritos à mão |

```python
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")

d = datetime(2023, 7, 5)
assert f"{d.day} de {MESES[d.month - 1]} de {d.year}" == "5 de julho de 2023"
```

### 6.5 Remover o zero à esquerda depende do sistema

Para gerar `"5/7/2023"` em vez de `"05/07/2023"`:

| Sistema | Código | Observação |
|---|---|---|
| Linux / macOS | `%-d/%-m/%Y` | Testado no Linux: `"5/7/2023"` |
| Windows | `%#d/%#m/%Y` | Comportamento da biblioteca C do Windows. **Não testado aqui**. No Linux, `%#d` sai com o zero (`05`) |

Nenhum dos dois faz parte da lista oficial de códigos do Python. Para funcionar em qualquer sistema, monte o texto com os atributos:

```python
d = datetime(2023, 7, 5)
assert f"{d.day}/{d.month}/{d.year}" == "5/7/2023"
```

---

## 7. ISO 8601: quando não usar strptime

**ISO 8601** é o padrão internacional `AAAA-MM-DDTHH:MM:SS`, com fuso opcional. Ele é usado em JSON, APIs e bancos de dados. Para esse formato existem métodos próprios, mais simples e mais rápidos que `strptime`:

```python
from datetime import datetime, timezone, timedelta

momento = datetime(2023, 7, 5, 14, 3, 9)
assert momento.isoformat() == "2023-07-05T14:03:09"
assert datetime.fromisoformat("2023-07-05T14:03:09") == momento

# Com fuso: -03:00 e o sufixo Z (UTC) são aceitos (Python 3.11+)
com_fuso = datetime.fromisoformat("2023-07-05T14:03:09-03:00")
assert com_fuso.utcoffset() == timedelta(hours=-3)
assert datetime.fromisoformat("2023-07-05T14:03:09Z").tzinfo == timezone.utc
```

| Situação | Use |
|---|---|
| Texto no padrão ISO (APIs, JSON, banco) | `fromisoformat()` / `isoformat()` |
| Texto em formato próprio (`05/07/2023`, `jul 5, 2023`) | `strptime()` / `strftime()` |
| Texto com fuso num formato próprio | `strptime` com `%z`, que aceita `-0300` e `-03:00` |

---

## 8. Validação de entrada em testes

### 8.1 Validador estrito para DD/MM/AAAA

O validador combina `strptime`, que garante que a data existe, com uma comparação de **ida e volta**, que garante o formato exato com zeros. Isso fecha a brecha da seção 6.1:

```python
from datetime import date, datetime

def ler_data_br(texto: str) -> date:
    """Converte 'DD/MM/AAAA' (estrito, com zeros) em date. Lança ValueError se inválido."""
    convertida = datetime.strptime(texto, "%d/%m/%Y")
    if convertida.strftime("%d/%m/%Y") != texto:   # ida e volta precisa dar o mesmo texto
        raise ValueError(f"formato deve ser DD/MM/AAAA: {texto!r}")
    return convertida.date()

assert ler_data_br("05/07/2023") == date(2023, 7, 5)
assert ler_data_br("29/02/2024") == date(2024, 2, 29)   # bissexto
```

### 8.2 Massa de teste negativa

Entradas que o validador deve **rejeitar**, cada uma representando uma classe de erro:

```python
entradas_invalidas = {
    "5/7/2023": "sem zeros à esquerda",
    "29/02/2023": "29/02 em ano não bissexto",
    "31/04/2023": "abril tem 30 dias",
    "00/07/2023": "dia zero",
    "05/13/2023": "mês 13",
    "07/05/23": "ano com 2 dígitos",
    "2023-07-05": "formato ISO em vez de BR",
    "05-07-2023": "separador errado",
    " 05/07/2023": "espaço no início",
    "05/07/2023 ": "espaço no fim",
    "": "vazio",
}

for texto, motivo in entradas_invalidas.items():
    try:
        ler_data_br(texto)
        raise AssertionError(f"deveria rejeitar {texto!r} ({motivo})")
    except ValueError:
        pass
```

| Técnica | Onde aparece |
|---|---|
| **Particionamento em classes de equivalência** (dividir as entradas em grupos que o sistema deve tratar igual e testar um representante de cada) | Cada chave do dicionário representa uma classe: separador, ano curto, data inexistente... |
| **Valores-limite** | Dia `00` e `31`, mês `13`, 29/02 em ano bissexto e não bissexto |
| **Mensagem do motivo no assert** | `f"deveria rejeitar {texto!r} ({motivo})"` mostra qual caso falhou |

### 8.3 Decisão de requisito: espaços

O validador acima **rejeita** espaços. Se o requisito pedir para aceitar `" 05/07/2023 "`, chame `texto.strip()` antes. Esse é um ponto a confirmar no requisito, e não algo para decidir no código sem avisar.

---

## 9. Comparação com Java

| Python | Java (`java.time`) |
|---|---|
| `data.strftime("%d/%m/%Y")` | `data.format(DateTimeFormatter.ofPattern("dd/MM/yyyy"))` |
| `datetime.strptime(texto, "%d/%m/%Y")` | `LocalDate.parse(texto, DateTimeFormatter.ofPattern("dd/MM/yyyy"))` |
| `ValueError` | `DateTimeParseException` |
| `%d` `%m` `%Y` | `dd` `MM` `yyyy` (ou `uuuu`) |
| `%H` `%M` `%S` | `HH` `mm` `ss` |
| `%a` / `%B` + locale do sistema | `EEE` / `MMMM` + `Locale` passado explicitamente (`Locale.of("pt", "BR")`) |
| `fromisoformat` / `isoformat` | `LocalDate.parse(texto)` / `toString()` (ISO por padrão) |
| Tolerante a 1 dígito em `%d` | `dd` exige 2 dígitos. `d` aceita 1 ou 2 |

**Atenção ao migrar entre as linguagens:** em Java, `MM` é **mês** e `mm` é **minuto**. Em Python, `%m` é mês e `%M` é minuto. A letra maiúscula e a minúscula trocam de papel.

---

## 10. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Data → texto | `data.strftime("%d/%m/%Y")` | Sempre com zeros à esquerda |
| Texto → data | `datetime.strptime(texto, "%d/%m/%Y")` | Sempre devolve `datetime`. Use `.date()` |
| Atalho | `f"{data:%d/%m/%Y}"` | Mesmos códigos |
| Falha | `ValueError` | "does not match", "out of range", "unconverted data" |
| Tolerância | `%d` aceita `5` e `05` na leitura | Valide com ida e volta |
| Ano curto | `%y` | 00–68 → 20xx, 69–99 → 19xx |
| Locale | `%a`, `%A`, `%b`, `%B`, `%p` | Mudam conforme o sistema |
| Sem zero à esquerda | `%-d` (Linux/macOS), `%#d` (Windows) | Prefira `f"{d.day}"` |
| ISO 8601 | `isoformat()` / `fromisoformat()` | Preferir para APIs e JSON |
| Validação estrita | `strptime` + ida e volta | Massa negativa por classe de erro |

---

## Fontes

- Códigos de formato de `strftime` e `strptime` (português): <https://docs.python.org/pt-br/3/library/datetime.html#format-codes>
- Comportamento de `strftime()` e `strptime()` (português): <https://docs.python.org/pt-br/3/library/datetime.html#strftime-and-strptime-behavior>
- `datetime.fromisoformat` (português): <https://docs.python.org/pt-br/3/library/datetime.html#datetime.datetime.fromisoformat>
- Aviso sobre dia do mês sem ano (issue do CPython citada no `DeprecationWarning`): <https://github.com/python/cpython/issues/70647>