# Fusos Horários em Python

Este guia explica como trabalhar com fusos horários (*time zones*) em Python. Ele cobre:

- UTC, *offset* e fuso;
- `datetime` sem fuso (*naive*) e com fuso (*aware*);
- as classes `timezone` e `ZoneInfo`;
- a diferença entre `replace` e `astimezone`;
- os horários que não existem ou que se repetem no horário de verão.

Também mostra como esses pontos aparecem em testes. A visão geral do módulo está no guia [Datas e Horas](datas-e-horas.md).

## Sumário

1. [Conceitos: UTC, offset e fuso](#1-conceitos-utc-offset-e-fuso)
2. [Naive × aware](#2-naive--aware)
3. [timezone: offset fixo](#3-timezone-offset-fixo)
4. [ZoneInfo: fuso real](#4-zoneinfo-fuso-real)
5. [Criar o horário atual com fuso](#5-criar-o-horário-atual-com-fuso)
6. [replace × astimezone](#6-replace--astimezone)
7. [Comparação e aritmética entre fusos](#7-comparação-e-aritmética-entre-fusos)
8. [Horário de verão: horas que não existem e horas repetidas](#8-horário-de-verão-horas-que-não-existem-e-horas-repetidas)
9. [Boas práticas](#9-boas-práticas)
10. [Fusos em testes de software](#10-fusos-em-testes-de-software)
11. [Comparação com Java](#11-comparação-com-java)
12. [Tabela-resumo](#12-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13.

---

## 1. Conceitos: UTC, offset e fuso

| Termo | Significado | Exemplo |
|---|---|---|
| **UTC** (*Coordinated Universal Time*) | Referência mundial de horário, sem horário de verão. Todos os fusos são definidos em relação a ele | `13:00 UTC` |
| **Offset** (deslocamento) | Diferença em relação ao UTC num **instante específico** | `-03:00`, `+01:00` |
| **Fuso** (*time zone*) | Uma **região** com suas regras de horário, inclusive o histórico de mudanças e o horário de verão | `America/Sao_Paulo`, `Europe/Oslo` |
| **IANA tz database** | Base pública que registra as regras de todos os fusos do mundo, atualizada quando um país muda a lei | Usada por Python, Java, Linux, bancos de dados |
| **Horário de verão** (DST, *Daylight Saving Time*) | Período em que a região adianta o relógio, mudando o offset | Oslo: `+01:00` no inverno, `+02:00` no verão |

**A distinção mais importante:** um **offset** é um número, enquanto um **fuso** é uma regra que define qual offset vale em cada data. Oslo é **um fuso** que usa **dois offsets** ao longo do ano.

**Exemplo cotidiano:** o fuso é o "endereço do relógio". "São Paulo" diz em qual relógio você está olhando. O offset (`-03:00`) é a distância daquele relógio para o relógio de referência (UTC) naquele momento.

**Relação com a física:** UTC funciona como um **referencial único**. Cada fuso é um referencial deslocado, e converter entre fusos é **mudar de referencial** sem mudar o evento observado. O instante é o mesmo, só a leitura do relógio muda.

### 1.1 Fusos do Brasil

| Fuso IANA | Offset atual | Exemplos de região |
|---|---|---|
| `America/Noronha` | -02:00 | Fernando de Noronha |
| `America/Sao_Paulo` | -03:00 | Sudeste, Sul, Goiás, DF (horário de Brasília) |
| `America/Manaus` | -04:00 | Amazonas (maior parte) |
| `America/Rio_Branco` | -05:00 | Acre |

O Brasil aboliu o horário de verão em 2019, mas a base IANA guarda o histórico. Testado:

| Data | Offset de `America/Sao_Paulo` |
|---|---|
| 15/01/2018 (horário de verão) | -02:00 |
| 15/01/2020 | -03:00 |

Isso mostra por que usar o **fuso** em vez de um offset fixo: cálculos com datas antigas continuam corretos.

---

## 2. Naive × aware

| Tipo | `tzinfo` | Significado | Exemplo |
|---|---|---|---|
| **Naive** (ingênuo) | `None` | Um horário de relógio sem saber de qual lugar | `datetime(2026, 12, 13, 10, 0)` |
| **Aware** (consciente) | Um fuso | Um **instante exato** no mundo | `datetime(2026, 12, 13, 10, 0, tzinfo=ZoneInfo("America/Sao_Paulo"))` |

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

SP = ZoneInfo("America/Sao_Paulo")

ingenuo = datetime(2026, 12, 13, 10, 0)
consciente = datetime(2026, 12, 13, 10, 0, tzinfo=SP)

assert ingenuo.tzinfo is None and ingenuo.utcoffset() is None
assert consciente.utcoffset() == timedelta(hours=-3)
assert consciente.isoformat() == "2026-12-13T10:00:00-03:00"

# Misturar naive com aware em comparação ou subtração é erro
try:
    ingenuo < consciente
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    assert "offset-naive and offset-aware" in str(erro)
```

**Exemplo cotidiano:** "a reunião é às 10h" é *naive*. Para alguém em Lisboa, essa frase não diz quando entrar na chamada. "A reunião é às 10h, horário de Brasília" é *aware*: qualquer pessoa no mundo consegue calcular o seu horário.

| Quando naive é aceitável | Quando usar aware |
|---|---|
| Sistema local, um único fuso, sem integração | APIs, bancos de dados, logs, usuários em fusos diferentes |
| Datas sem horário (`date`), como aniversários | Qualquer instante que precise ser comparado entre sistemas |

---

## 3. timezone: offset fixo

A classe `timezone`, de `datetime`, representa um **offset fixo**, que nunca muda.

```python
assert str(timezone.utc) == "UTC"
assert str(timezone(timedelta(hours=-3))) == "UTC-03:00"
assert str(timezone(timedelta(hours=-3), "BRT")) == "BRT"              # nome opcional
assert str(timezone(timedelta(hours=5, minutes=30))) == "UTC+05:30"    # Índia: meia hora

# Limite: o offset precisa estar entre -24h e +24h (sem incluir)
try:
    timezone(timedelta(hours=25))
    raise AssertionError("deveria ter lançado ValueError")
except ValueError:
    pass
```

| Uso adequado | Uso inadequado |
|---|---|
| `timezone.utc`, a forma padrão de representar UTC | Representar uma **cidade** ou **país** (Oslo, Nova York, Brasil antes de 2019) |
| Offset informado explicitamente por uma API (`-03:00`) | Regiões com horário de verão: erra durante parte do ano |

`datetime.UTC` (Python 3.11+) é um atalho para `timezone.utc`.

---

## 4. ZoneInfo: fuso real

`zoneinfo.ZoneInfo` faz parte da biblioteca padrão desde o Python 3.9 e representa um **fuso IANA completo**, com horário de verão e histórico.

```python
OSLO = ZoneInfo("Europe/Oslo")

assert datetime(2026, 12, 13, 12, tzinfo=OSLO).utcoffset() == timedelta(hours=1)  # inverno
assert datetime(2026, 7, 1, 12, tzinfo=OSLO).utcoffset() == timedelta(hours=2)    # verão
assert datetime(2026, 12, 13, 12, tzinfo=OSLO).strftime("%Z") == "CET"            # sigla muda
assert datetime(2026, 7, 1, 12, tzinfo=OSLO).strftime("%Z") == "CEST"

# Nome inválido
from zoneinfo import ZoneInfoNotFoundError
try:
    ZoneInfo("Brasil/Sao_Paulo")   # o certo é America/Sao_Paulo
    raise AssertionError("deveria ter lançado ZoneInfoNotFoundError")
except ZoneInfoNotFoundError:
    pass
```

| Ponto | Detalhe |
|---|---|
| Formato do nome | `Continente/Cidade`, em inglês: `America/Sao_Paulo`, `Europe/Oslo`, `Asia/Tokyo` |
| Lista completa | `zoneinfo.available_timezones()`: 599 nomes no ambiente testado |
| Nomes antigos | `Brazil/East` ainda existe como apelido, mas prefira `America/Sao_Paulo` |
| Siglas (`BRT`, `CET`, `EST`) | Não servem como chave: são ambíguas (`IST` é Índia, Irlanda e Israel). Use sempre o nome IANA |
| **Windows** | O Windows não traz a base IANA. Instale uma vez: `pip install tzdata`. Sem isso, `ZoneInfo(...)` lança `ZoneInfoNotFoundError` |

### 4.1 zoneinfo × pytz

| | `zoneinfo` | `pytz` |
|---|---|---|
| Instalação | Biblioteca padrão (3.9+) | Pacote externo |
| Uso | `datetime(..., tzinfo=ZoneInfo(...))` funciona direto | `tzinfo=` dá offset errado (LMT: `-03:06` para São Paulo). Exige `fuso.localize(datetime)` |
| Situação | Recomendação atual | Legado: ainda aparece em código antigo e em cursos |

---

## 5. Criar o horário atual com fuso

```python
from datetime import UTC

agora_utc = datetime.now(UTC)
agora_sp = datetime.now(SP)

assert agora_utc.tzinfo is UTC
assert agora_sp.utcoffset() == timedelta(hours=-3)
assert abs(agora_utc - agora_sp) < timedelta(seconds=1)   # praticamente o mesmo instante
```

> As duas chamadas a `now()` acontecem em microssegundos diferentes, então `agora_utc == agora_sp` falha de forma intermitente (aconteceu na verificação deste guia). Comparar com tolerância é o jeito correto de testar horários obtidos do relógio.

| Forma | Resultado | Situação |
|---|---|---|
| `datetime.now(UTC)` | Aware, em UTC | ✅ Recomendado |
| `datetime.now(ZoneInfo("America/Sao_Paulo"))` | Aware, no fuso pedido | ✅ Recomendado |
| `datetime.now()` | Naive, no fuso do computador | ⚠️ Depende da máquina |
| `datetime.utcnow()` | **Naive**, com o relógio de UTC | ❌ Obsoleto desde o Python 3.12 (`DeprecationWarning`). Devolve um horário de UTC **sem** dizer que é UTC |

O `utcnow()` é perigoso porque um código que o recebe trata o valor como horário **local**: mostra 13:00 quando em São Paulo são 10:00.

---

## 6. replace × astimezone

Esta é a diferença que mais gera defeitos.

| Método | O que faz | O instante muda? | Exemplo (10:00 em SP) |
|---|---|---|---|
| `replace(tzinfo=OSLO)` | **Troca a etiqueta** do fuso e mantém os números do relógio | **Sim**: vira outro instante | `10:00+01:00` |
| `astimezone(OSLO)` | **Converte**: calcula que horas são em Oslo naquele mesmo instante | Não | `14:00+01:00` |

```python
reuniao_sp = datetime(2026, 12, 13, 10, 0, tzinfo=SP)

etiqueta_trocada = reuniao_sp.replace(tzinfo=OSLO)
convertida = reuniao_sp.astimezone(OSLO)

assert etiqueta_trocada.hour == 10 and etiqueta_trocada != reuniao_sp   # outro instante
assert convertida.hour == 14 and convertida == reuniao_sp               # mesmo instante
```

**Exemplo cotidiano:** uma reunião marcada para 10h em São Paulo. `astimezone` é perguntar "que horas vão ser em Oslo quando a reunião começar?" (14h). `replace` é mandar o convite dizendo "10h, horário de Oslo": a pessoa entra 4 horas antes.

| Quando usar `replace(tzinfo=...)` | Quando usar `astimezone(...)` |
|---|---|
| Dar fuso a um horário **naive** que você **sabe** em que fuso está (ex.: lido de um formulário de usuário de SP) | Converter um horário **aware** para exibir em outro fuso |

```python
# Uso correto do replace: o texto veio de um formulário em SP, sem fuso
digitado = datetime.strptime("13/12/2026 10:00", "%d/%m/%Y %H:%M")   # naive
com_fuso = digitado.replace(tzinfo=SP)                                # agora é aware
assert com_fuso.astimezone(UTC).hour == 13
```

**Atenção:** `astimezone()` num horário **naive** não lança erro. Ele **assume que o horário é do fuso do computador**, e o resultado muda conforme a máquina em que o código roda.

---

## 7. Comparação e aritmética entre fusos

### 7.1 Comparação

Horários aware são comparados pelo **instante**, e não pelos números do relógio:

```python
sp = datetime(2026, 12, 13, 10, 0, tzinfo=SP)
oslo = sp.astimezone(OSLO)       # 14:00 em Oslo
utc = sp.astimezone(UTC)         # 13:00 em UTC

assert sp == oslo == utc                 # mesmo instante
assert len({sp, oslo, utc}) == 1         # num set, são o mesmo elemento
```

### 7.2 Aritmética: mesmo fuso × fusos diferentes

Este comportamento tem uma regra que não é intuitiva:

| Situação | Como a subtração é feita | Resultado na troca para o horário de verão |
|---|---|---|
| Os dois horários com **o mesmo** `tzinfo` | Pelo **relógio de parede** (ignora a mudança de offset) | 1 dia |
| Horários com `tzinfo` **diferentes** | Pelo **instante real** (converte para UTC) | 23 horas |

```python
# Em 29/03/2026 Oslo adiantou o relógio (+01:00 → +02:00)
sabado = datetime(2026, 3, 28, 12, tzinfo=OSLO)
domingo = datetime(2026, 3, 29, 12, tzinfo=OSLO)

assert domingo - sabado == timedelta(days=1)                     # mesmo tzinfo: relógio
assert domingo - sabado.astimezone(UTC) == timedelta(hours=23)   # tzinfo diferentes: real
```

| Para medir | Faça |
|---|---|
| Tempo decorrido real (SLA, timeout, cobrança por hora) | Converta os dois para UTC antes de subtrair |
| Regra de calendário ("mesmo horário amanhã") | Some `timedelta(days=1)` no fuso local |

O guia [timedelta](timedelta.md#52-horário-de-verão-a-soma-segue-o-relógio-de-parede) detalha a soma.

---

## 8. Horário de verão: horas que não existem e horas repetidas

Quando uma região muda o relógio, acontecem duas situações especiais. Os exemplos usam Nova York (`America/New_York`), onde os dois casos ocorreram em 2026.

### 8.1 Hora repetida (relógio volta) e o atributo `fold`

Em 01/11/2026, às 2h, Nova York voltou o relógio para 1h. O intervalo **01:00–01:59 aconteceu duas vezes**: primeiro com offset -04:00 e depois com -05:00.

O atributo **`fold`** escolhe qual das duas:

| `fold` | Qual ocorrência | Offset | Em UTC |
|---|---|---|---|
| `0` (padrão) | A primeira | -04:00 | 05:30 |
| `1` | A segunda | -05:00 | 06:30 |

```python
NY = ZoneInfo("America/New_York")

primeira = datetime(2026, 11, 1, 1, 30, tzinfo=NY)      # fold=0
segunda = primeira.replace(fold=1)

assert primeira.utcoffset() == timedelta(hours=-4)
assert segunda.utcoffset() == timedelta(hours=-5)
assert segunda.astimezone(UTC) - primeira.astimezone(UTC) == timedelta(hours=1)

# ARMADILHA: com o mesmo tzinfo, == compara o relógio e ignora o fold
assert primeira == segunda   # True, apesar de serem instantes diferentes!
```

A última linha é um comportamento documentado do Python: a comparação entre horários com o mesmo `tzinfo` usa os números do relógio, e o `fold` não entra. Para comparar instantes de forma segura, converta para UTC.

### 8.2 Hora que não existe (relógio adianta)

Em 08/03/2026, às 2h, Nova York adiantou o relógio para 3h. O intervalo **02:00–02:59 não existiu**.

```python
inexistente = datetime(2026, 3, 8, 2, 30, tzinfo=NY)   # não lança erro
assert inexistente.utcoffset() == timedelta(hours=-5)  # usa o offset de antes da mudança

# Ao converter para UTC e voltar, o horário é "corrigido"
assert inexistente.astimezone(UTC).astimezone(NY).hour == 3
```

O Python **não avisa** que o horário não existe. Ele aceita e usa o offset anterior à mudança.

| Situação | Python | Risco |
|---|---|---|
| Hora repetida | Aceita. `fold` escolhe a ocorrência | Dois eventos diferentes parecem iguais com `==` |
| Hora inexistente | Aceita sem aviso | Agendamento para um horário que nunca acontece |

O Brasil não tem horário de verão hoje, mas sistemas com usuários ou servidores no exterior encontram esses casos.

---

## 9. Boas práticas

| Prática | Motivo |
|---|---|
| **Guardar em UTC, exibir no fuso do usuário** | Um único referencial para comparar, ordenar e calcular. A conversão acontece só na tela |
| Usar `ZoneInfo` com nome IANA, nunca sigla | Siglas são ambíguas. O nome IANA tem as regras completas |
| Evitar offset fixo para regiões | Erra no horário de verão e em mudanças de lei |
| `datetime.now(UTC)` em vez de `utcnow()` | O resultado é aware. `utcnow()` está obsoleto |
| Trocar dados entre sistemas em ISO 8601 com offset | `2026-12-13T13:00:00+00:00` não deixa dúvida |
| Converter para UTC antes de medir duração | Evita os erros de horário de verão |
| No Windows, `pip install tzdata` | Sem ele, `ZoneInfo` não encontra os fusos |

```python
# Fluxo recomendado
registro = datetime(2026, 12, 13, 13, 0, tzinfo=UTC)                  # salvo no banco em UTC
assert registro.isoformat() == "2026-12-13T13:00:00+00:00"            # trafega em ISO 8601
assert registro.astimezone(SP).strftime("%d/%m/%Y %H:%M") == "13/12/2026 10:00"   # exibido em SP
```

---

## 10. Fusos em testes de software

### 10.1 Defeitos comuns

| Defeito | Como aparece | Como testar |
|---|---|---|
| Teste passa local e falha no CI | Máquina em -03:00, servidor de CI em UTC | Rodar a suíte com outro fuso no sistema (em Linux/macOS, a variável de ambiente `TZ=UTC`) e usar datas aware |
| `replace` no lugar de `astimezone` | Horário exibido com 3 ou 4 horas de diferença | Testar a conversão com valores conhecidos (10h SP = 13h UTC = 14h Oslo em dezembro) |
| `utcnow()` tratado como local | Registro gravado com 3 horas de diferença | Verificar que todo horário salvo tem `tzinfo` |
| Relatório "do dia" incompleto | Corte à meia-noite UTC em vez da meia-noite local | Massa de teste com eventos entre 21:00 e 23:59 de SP (já é o dia seguinte em UTC) |
| Agendamento em hora inexistente | Tarefa marcada para 02:30 num dia de mudança de horário | Datas de transição do horário de verão como valores-limite |

### 10.2 Valores-limite de fuso

| Caso | Exemplo |
|---|---|
| Virada de dia entre fusos | 23:30 em SP = 02:30 do **dia seguinte** em UTC |
| Virada de ano entre fusos | 31/12 às 22:00 em SP = 01/01 em UTC |
| Início do horário de verão (hora inexistente) | 08/03/2026 02:30 em Nova York |
| Fim do horário de verão (hora repetida) | 01/11/2026 01:30 em Nova York, `fold=0` e `fold=1` |
| Offset com meia hora | Índia, `+05:30` |
| Fuso com histórico | SP em janeiro de 2018 (-02:00) × janeiro de 2020 (-03:00) |

```python
# Virada de dia: evento às 23:30 em SP pertence a qual dia em UTC?
evento = datetime(2026, 12, 13, 23, 30, tzinfo=SP)
assert evento.date().day == 13                    # dia 13 em SP
assert evento.astimezone(UTC).date().day == 14    # dia 14 em UTC
```

Esse último caso é o que mais derruba relatórios diários: o mesmo evento pertence a dias diferentes, conforme o fuso usado no corte.

---

## 11. Comparação com Java

| Python | Java (`java.time`) |
|---|---|
| `datetime` naive | `LocalDateTime` |
| `datetime` aware com `ZoneInfo` | `ZonedDateTime` |
| `datetime` aware com `timezone` (offset fixo) | `OffsetDateTime` |
| Instante em UTC | `Instant` |
| `ZoneInfo("America/Sao_Paulo")` | `ZoneId.of("America/Sao_Paulo")` |
| `timezone(timedelta(hours=-3))` | `ZoneOffset.ofHours(-3)` |
| `timezone.utc` / `datetime.UTC` | `ZoneOffset.UTC` |
| `dt.astimezone(fuso)` | `zdt.withZoneSameInstant(zona)` |
| `dt.replace(tzinfo=fuso)` | `zdt.withZoneSameLocal(zona)` |
| `fold=0` / `fold=1` | `withEarlierOffsetAtOverlap()` / `withLaterOffsetAtOverlap()` |
| `datetime.now(UTC)` | `Instant.now()` |
| Base IANA: sistema ou `tzdata` | Embutida na JVM, atualizada com o Java |

O Java deixa explícita no **nome do método** a mesma diferença da seção 6: `withZoneSameInstant` (converter) e `withZoneSameLocal` (trocar a etiqueta).

---

## 12. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Naive | `tzinfo=None` | Não é um instante exato |
| Aware | `tzinfo=ZoneInfo(...)` ou `timezone(...)` | Instante exato. Não se mistura com naive |
| Offset fixo | `timezone(timedelta(hours=-3))` | Não acompanha o horário de verão |
| Fuso real | `ZoneInfo("America/Sao_Paulo")` | Nome IANA. No Windows: `pip install tzdata` |
| UTC | `datetime.UTC` / `timezone.utc` | Referencial para guardar e comparar |
| Agora | `datetime.now(UTC)` | `utcnow()` está obsoleto |
| Converter | `astimezone(fuso)` | Mesmo instante, outro relógio |
| Trocar etiqueta | `replace(tzinfo=fuso)` | Muda o instante. Só para dar fuso a um naive |
| Comparação | `==`, `<` | Por instante, mas com o mesmo `tzinfo` usa o relógio e ignora o `fold` |
| Duração real | Converter para UTC e subtrair | Mesmo `tzinfo` = diferença de relógio |
| Hora repetida | `fold=0` / `fold=1` | `==` não distingue |
| Hora inexistente | Aceita sem aviso | Testar datas de transição |

---

## Fontes

- Documentação de `zoneinfo`, incluindo `tzdata` no Windows (português): <https://docs.python.org/pt-br/3/library/zoneinfo.html>
- Objetos `timezone` e atributo `fold` (português): <https://docs.python.org/pt-br/3/library/datetime.html#timezone-objects>
- Obsolescência de `datetime.utcnow()` (português): <https://docs.python.org/pt-br/3/library/datetime.html#datetime.datetime.utcnow>
- PEP 495, sobre o atributo `fold` e horas repetidas: <https://peps.python.org/pep-0495/>
- Base de fusos IANA: <https://www.iana.org/time-zones>