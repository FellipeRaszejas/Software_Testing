# Datas e Horas em Python

Este guia cobre o módulo `datetime`. Os temas são:

- os tipos `date`, `time`, `datetime` e `timedelta`;
- a conversão entre data e texto (`strftime`/`strptime`);
- fusos horários com `zoneinfo`;
- as armadilhas que mais geram defeitos em testes.

Os exemplos seguem as aulas do módulo 04 da DIO e corrigem os pontos desatualizados delas.

## Sumário

1. [Visão geral do módulo](#1-visão-geral-do-módulo)
2. [date, time e datetime](#2-date-time-e-datetime)
3. [timedelta: durações e prazos](#3-timedelta-durações-e-prazos)
4. [Formatação: strftime, strptime e ISO 8601](#4-formatação-strftime-strptime-e-iso-8601)
5. [Fusos horários](#5-fusos-horários)
6. [Correções em relação ao material da DIO](#6-correções-em-relação-ao-material-da-dio)
7. [Datas em testes de software](#7-datas-em-testes-de-software)
8. [Comparação com Java](#8-comparação-com-java)
9. [Tabela-resumo](#9-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Cada arquivo lista o significado dos seus marcadores no cabeçalho.

---

## 1. Visão geral do módulo

`datetime` é o módulo da biblioteca padrão para trabalhar com datas, horários e durações. Não precisa de instalação.

| Tipo | Representa | Exemplo | `str()` |
|---|---|---|---|
| `date` | Uma data do calendário | `date(2023, 7, 19)` | `2023-07-19` |
| `time` | Um horário do dia, sem data | `time(8, 30)` | `08:30:00` |
| `datetime` | Data + horário | `datetime(2023, 7, 19, 8, 30)` | `2023-07-19 08:30:00` |
| `timedelta` | Uma **duração** (diferença entre momentos) | `timedelta(days=10)` | `10 days, 0:00:00` |
| `timezone` / `ZoneInfo` | Um fuso horário | `ZoneInfo("America/Sao_Paulo")` | — |

**Exemplo cotidiano:** num boleto, a **data** de vencimento é um `date`. O "pagável até as 22h" é um `time`. O registro do pagamento ("19/07/2023 às 14:32") é um `datetime`. Os "10 dias de prazo" são um `timedelta`.

**Cuidado com o nome repetido:** o **módulo** se chama `datetime` e tem uma **classe** também chamada `datetime`.

| Importação | Como usar |
|---|---|
| `import datetime` | `datetime.date(...)`, `datetime.datetime(...)` |
| `from datetime import date, datetime` | `date(...)`, `datetime(...)` |

As duas formas funcionam. O erro comum é misturar: depois de `from datetime import datetime`, escrever `datetime.date(2023, 7, 19)` não cria uma data, porque `datetime.date` passa a ser o **método** `.date()` da classe.

---

## 2. date, time e datetime

Arquivo: [`date-datetime-time.py`](date-datetime-time.py)

```python
# Os três tipos básicos do módulo datetime: date, time e datetime.
# Marcadores de tema nos comentários:
#   [1] date: só a data (ano, mês, dia)
#   [2] time: só o horário (hora, minuto, segundo, microssegundo)
#   [3] datetime: data + horário no mesmo objeto
#   [4] valores inválidos são barrados na criação (ValueError)
import datetime  # o MÓDULO se chama datetime; dentro dele há a CLASSE datetime.datetime

# --------------------- [1] date ---------------------

d = datetime.date(2023, 7, 19)
assert str(d) == "2023-07-19"  # str() usa o formato ISO 8601: AAAA-MM-DD
assert (d.year, d.month, d.day) == (2023, 7, 19)

# Formatação BR e parsing ISO (útil em validações de entrada/saída)
assert d.strftime("%d/%m/%Y") == "19/07/2023"
assert datetime.date.fromisoformat("2023-07-19") == d

# Diferença entre duas datas gera um timedelta
vencimento = datetime.date(2023, 7, 29)
assert (vencimento - d).days == 10
assert isinstance(vencimento - d, datetime.timedelta)

# [1] Dia da semana: weekday() começa em 0 = segunda; isoweekday() em 1 = segunda
assert d.weekday() == 2  # quarta-feira
assert d.isoweekday() == 3

# [1] Datas podem ser comparadas e ordenadas
assert d < vencimento
assert sorted([vencimento, d]) == [d, vencimento]

# --------------------- [2] time ---------------------

abertura = datetime.time(8, 30)
assert str(abertura) == "08:30:00"
assert abertura < datetime.time(18, 0)
assert (abertura.hour, abertura.minute, abertura.second) == (8, 30, 0)

# --------------------- [3] datetime ---------------------

entrada = datetime.datetime(2023, 7, 19, 8, 30)
assert str(entrada) == "2023-07-19 08:30:00"
assert entrada.date() == d  # separa a data
assert entrada.time() == abertura  # separa o horário
assert datetime.datetime.combine(d, abertura) == entrada  # junta os dois

# [3] datetime sem horário informado começa à meia-noite
assert datetime.datetime(2023, 7, 19).time() == datetime.time(0, 0)

# [1] [3] date e datetime NÃO se comparam diretamente
try:
    d < entrada
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

# --------------------- [4] validação na criação ---------------------

# Ano bissexto: 29/02 existe em 2024, não em 2023
assert datetime.date(2024, 2, 29).day == 29
for ano, mes, dia in [(2023, 2, 29), (2026, 4, 31), (2026, 13, 1), (2026, 1, 0)]:
    try:
        datetime.date(ano, mes, dia)
        raise AssertionError(f"{dia}/{mes}/{ano} deveria ser inválida")
    except ValueError:
        pass

try:
    datetime.time(24, 0)  # horas vão de 0 a 23
    raise AssertionError("deveria ter lançado ValueError")
except ValueError:
    pass

# Limites do tipo date
assert datetime.date.min == datetime.date(1, 1, 1)
assert datetime.date.max == datetime.date(9999, 12, 31)

print(d, abertura, entrada, sep=" | ")
print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
2023-07-19 | 08:30:00 | 2023-07-19 08:30:00
Todos os asserts passaram.
```

### 2.1 Pontos importantes

| Ponto | Detalhe |
|---|---|
| Objetos imutáveis | Não existe `d.day = 20`. Para "alterar", crie outro: `d.replace(day=20)` |
| Validação automática | Datas impossíveis (`31/04`, `29/02/2023`, mês 13) lançam `ValueError` já na criação |
| `weekday()` × `isoweekday()` | Segunda = `0` no primeiro e `1` no segundo. Domingo = `6` e `7` |
| `date` × `datetime` | Não se comparam diretamente (`TypeError`). Converta com `.date()` antes |
| `date.today()` / `datetime.now()` | Leem o relógio do sistema. Mudam a cada execução (ver seção 7) |

---

## 3. timedelta: durações e prazos

`timedelta` representa uma **duração**. Ele aparece quando você subtrai dois momentos, e serve para somar um prazo a uma data.

| Operação | Resultado |
|---|---|
| `date - date` | `timedelta` |
| `date + timedelta` | `date` |
| `datetime - datetime` | `timedelta` |
| `datetime ± timedelta` | `datetime` |
| `timedelta * 2`, `timedelta / 2` | `timedelta` |

**Exemplo cotidiano:** uma oficina recebe o carro hoje e promete entregar em 45 dias. A data de chegada é um `datetime`, o prazo é um `timedelta`, e a entrega é a soma dos dois.

Arquivo: [`timedelta-prazos.py`](timedelta-prazos.py)

```python
# timedelta: duração entre dois momentos e cálculo de prazos.
# Marcadores de tema nos comentários:
#   [1] criar e somar/subtrair durações
#   [2] atributos do timedelta: days, seconds, total_seconds()
#   [3] exemplo da DIO (oficina) corrigido: prazo SOMA dias
#   [4] "agora" injetado: testes que não dependem do relógio
from datetime import date, datetime, timedelta

# --------------------- [1] operações básicas ---------------------

assert date(2023, 7, 19) + timedelta(days=10) == date(2023, 7, 29)
assert date(2023, 7, 19) - timedelta(days=19) == date(2023, 6, 30)  # vira o mês sozinho
assert date(2023, 12, 31) + timedelta(days=1) == date(2024, 1, 1)  # vira o ano
assert date(2024, 2, 28) + timedelta(days=1) == date(2024, 2, 29)  # sabe que 2024 é bissexto

resultado = datetime(2023, 7, 25, 10, 19, 20) - timedelta(hours=1)
assert resultado.time().isoformat() == "09:19:20"

# [1] timedelta não aceita meses nem anos (têm tamanhos variáveis)
try:
    timedelta(months=1)
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

# --------------------- [2] atributos ---------------------

duracao = timedelta(days=1, hours=3)
assert duracao.days == 1
assert duracao.seconds == 3 * 3600  # só a parte que sobra além dos dias
assert duracao.total_seconds() == 27 * 3600  # duração inteira em segundos

# [2] Armadilha: .seconds NÃO é o total; use total_seconds()
dois_dias = timedelta(days=2)
assert dois_dias.seconds == 0
assert dois_dias.total_seconds() == 172_800

# [2] Duração negativa: days fica negativo e seconds positivo
uma_hora_antes = timedelta(hours=-1)
assert (uma_hora_antes.days, uma_hora_antes.seconds) == (-1, 82_800)
assert uma_hora_antes.total_seconds() == -3600

# --------------------- [3] [4] oficina (base: aula da DIO) ---------------------

DIAS_DE_SERVICO = {"P": 30, "M": 45, "G": 60}  # [3] dicionário no lugar de if/elif repetido


def previsao_de_entrega(tipo_carro, chegada=None):
    """Data prevista de entrega conforme o porte do carro (P, M ou G)."""
    if tipo_carro not in DIAS_DE_SERVICO:
        raise ValueError(f"tipo de carro inválido: {tipo_carro!r}")
    chegada = chegada or datetime.now()  # [4] em produção usa o relógio; em teste, uma data fixa
    return chegada + timedelta(days=DIAS_DE_SERVICO[tipo_carro])  # [3] SOMA: entrega é no futuro


CHEGADA = datetime(2026, 12, 13, 9, 0)  # [4] data fixa: o teste dá o mesmo resultado sempre

assert previsao_de_entrega("P", CHEGADA) == datetime(2027, 1, 12, 9, 0)
assert previsao_de_entrega("M", CHEGADA) == datetime(2027, 1, 27, 9, 0)
assert previsao_de_entrega("G", CHEGADA) == datetime(2027, 2, 11, 9, 0)
assert previsao_de_entrega("M", CHEGADA) > CHEGADA  # a entrega nunca é antes da chegada

try:
    previsao_de_entrega("XL", CHEGADA)
    raise AssertionError("deveria ter lançado ValueError")
except ValueError:
    pass

# Sem data fixa o resultado muda a cada execução; só dá para testar a relação
assert previsao_de_entrega("P") > datetime.now()

# --------------------- regra de negócio: atraso de boleto ---------------------


def dias_de_atraso(vencimento, pagamento):
    """0 se pago até o vencimento; senão, quantos dias passou."""
    return max(0, (pagamento - vencimento).days)


VENC = date(2023, 7, 29)
assert dias_de_atraso(VENC, date(2023, 7, 28)) == 0  # véspera
assert dias_de_atraso(VENC, date(2023, 7, 29)) == 0  # no dia
assert dias_de_atraso(VENC, date(2023, 7, 30)) == 1  # dia seguinte
assert dias_de_atraso(VENC, date(2023, 8, 29)) == 31

print("Entrega prevista (M):", previsao_de_entrega("M", CHEGADA))
print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Entrega prevista (M): 2027-01-27 09:00:00
Todos os asserts passaram.
```

### 3.1 Armadilhas do timedelta

| Armadilha | Exemplo | Correto |
|---|---|---|
| `.seconds` não é o total | `timedelta(days=2).seconds == 0` | `.total_seconds() == 172800` |
| Duração negativa "estranha" | `timedelta(hours=-1)` vira `days=-1, seconds=82800` | Use `total_seconds()` para comparar |
| Sem meses e anos | `timedelta(months=1)` lança `TypeError` | Meses têm 28 a 31 dias. Para "mais um mês", use `date.replace(month=...)` tratando o fim do mês, ou a biblioteca externa `dateutil.relativedelta` |
| Prazo no sentido errado | `chegada - timedelta(...)` para uma entrega | Prazo futuro **soma** (ver seção 6) |

---

## 4. Formatação: strftime, strptime e ISO 8601

| Método | Direção | Memorizar |
|---|---|---|
| `strftime(mascara)` | `datetime` → `str` | **f** de *format* (formatar para exibir) |
| `strptime(texto, mascara)` | `str` → `datetime` | **p** de *parse* (interpretar a entrada) |
| `isoformat()` / `fromisoformat()` | Ida e volta no padrão ISO 8601 | Formato para APIs, JSON e bancos de dados |

Códigos mais usados na máscara:

| Código | Significado | Exemplo |
|---|---|---|
| `%d` | Dia com 2 dígitos | `05` |
| `%m` | Mês com 2 dígitos | `07` |
| `%Y` / `%y` | Ano com 4 / 2 dígitos | `2023` / `23` |
| `%H` / `%M` / `%S` | Hora (0–23) / minuto / segundo | `14` / `05` / `09` |
| `%a` / `%A` | Dia da semana abreviado / completo, **depende do locale** | `Fri` / `Friday` |
| `%b` / `%B` | Mês abreviado / completo, **depende do locale** | `Oct` / `October` |
| `%z` | Deslocamento do fuso | `-0300` |

**Locale:** a configuração regional do sistema (idioma, formato de números e datas). Em muitos ambientes, inclusive servidores e CI, o padrão é inglês.

Arquivo: [`formatacao-strftime-strptime.py`](formatacao-strftime-strptime.py)

```python
# Converter data <-> texto: strftime (data -> str) e strptime (str -> data).
# Marcadores de tema nos comentários:
#   [1] strftime: formata (f de format)
#   [2] strptime: interpreta texto (p de parse)
#   [3] ISO 8601: isoformat() / fromisoformat()
#   [4] validação de entrada: texto inválido vira ValueError
#   [5] dia da semana em português sem depender do locale
from datetime import date, datetime

momento = datetime(2023, 10, 20, 10, 20, 5)

# --------------------- [1] strftime ---------------------

assert momento.strftime("%d/%m/%Y") == "20/10/2023"
assert momento.strftime("%d/%m/%Y %H:%M") == "20/10/2023 10:20"
assert momento.strftime("%H:%M:%S") == "10:20:05"
assert momento.strftime("%y") == "23"  # ano com 2 dígitos
assert date(2023, 1, 5).strftime("%d/%m") == "05/01"  # zero à esquerda

# --------------------- [2] strptime ---------------------

convertida = datetime.strptime("2023-10-20 10:20", "%Y-%m-%d %H:%M")
assert convertida == datetime(2023, 10, 20, 10, 20)
assert type(convertida) is datetime  # strptime sempre devolve datetime

so_data = datetime.strptime("19/07/2023", "%d/%m/%Y").date()  # .date() se só quiser a data
assert so_data == date(2023, 7, 19)

# [1] [2] Ida e volta com a mesma máscara devolve o valor original
MASCARA_BR = "%d/%m/%Y %H:%M"
texto = momento.strftime(MASCARA_BR)
assert datetime.strptime(texto, MASCARA_BR) == momento.replace(second=0)  # a máscara não tem segundos

# --------------------- [3] ISO 8601 ---------------------

assert momento.isoformat() == "2023-10-20T10:20:05"
assert datetime.fromisoformat("2023-10-20T10:20:05") == momento
assert date.fromisoformat("2023-07-19") == date(2023, 7, 19)

# --------------------- [4] validação de entrada ---------------------


def ler_data_br(texto):
    """Converte 'DD/MM/AAAA' em date; lança ValueError se for inválida."""
    return datetime.strptime(texto.strip(), "%d/%m/%Y").date()


assert ler_data_br(" 29/02/2024 ") == date(2024, 2, 29)  # bissexto, espaços removidos

entradas_invalidas = [
    "29/02/2023",  # 2023 não é bissexto
    "31/04/2026",  # abril tem 30 dias
    "2026-12-13",  # formato ISO em vez de BR
    "13/12/26",  # ano com 2 dígitos
    "13-12-2026",  # separador errado
    "",  # vazio
    "13/12/2026 10:00",  # sobra texto
]
for entrada in entradas_invalidas:
    try:
        ler_data_br(entrada)
        raise AssertionError(f"{entrada!r} deveria ser rejeitada")
    except ValueError:
        pass

# --------------------- [5] dia da semana em português ---------------------

# %a / %A usam o locale do sistema: em muitos ambientes sai em inglês ("Fri")
DIAS_PT = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")


def dia_da_semana(d):
    return DIAS_PT[d.weekday()]  # weekday(): 0 = segunda ... 6 = domingo


assert dia_da_semana(date(2023, 10, 20)) == "sexta"
assert dia_da_semana(date(2026, 12, 13)) == "domingo"

print(momento.strftime(MASCARA_BR), "-", dia_da_semana(momento))
print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
20/10/2023 10:20 - sexta
Todos os asserts passaram.
```

**Uso em QA:** a lista `entradas_invalidas` é uma **massa de teste negativa**, isto é, dados que o sistema deve **rejeitar**. Ela cobre classes de erro diferentes: data impossível, formato trocado, ano curto, separador errado, vazio e texto sobrando. Cada classe pode esconder um defeito diferente no validador.

---

## 5. Fusos horários

### 5.1 Naive × aware

| Tipo | Tem fuso? | Exemplo | Uso |
|---|---|---|---|
| **Naive** (ingênuo) | Não | `datetime(2026, 12, 13, 12)` | Horários locais simples, sem viagem entre fusos |
| **Aware** (consciente) | Sim | `datetime(2026, 12, 13, 12, tzinfo=ZoneInfo("America/Sao_Paulo"))` | Sistemas com usuários ou servidores em fusos diferentes, APIs |

Comparar ou subtrair um naive com um aware lança `TypeError: can't compare offset-naive and offset-aware datetimes`.

### 5.2 Offset fixo × fuso real

| Forma | O que representa | Problema |
|---|---|---|
| `timezone(timedelta(hours=2))` | Um **deslocamento fixo** de +2h | Não acompanha o horário de verão |
| `ZoneInfo("Europe/Oslo")` | O **fuso real**, com todas as regras e mudanças históricas | Nenhum. É a forma recomendada |

Oslo usa +1 no inverno e +2 no verão. Um offset fixo de +2 erra em **1 hora** durante metade do ano.

**Exemplo cotidiano:** combinar "a reunião é às 14h, horário de Oslo" é diferente de combinar "a reunião é às 14h, UTC+2". O primeiro acompanha o relógio da cidade, e o segundo só bate com ele no verão europeu.

### 5.3 Código

> **No Windows:** `zoneinfo` usa a base de fusos IANA do sistema, que o Windows não traz. Instale uma vez com `pip install tzdata`. Sem isso, `ZoneInfo("America/Sao_Paulo")` lança `ZoneInfoNotFoundError`.

Arquivo: [`fusos-horarios.py`](fusos-horarios.py)

```python
# Fusos horários: datetime "ingênuo" x "consciente", zoneinfo e conversões.
# Marcadores de tema nos comentários:
#   [1] naive (sem fuso) x aware (com fuso)
#   [2] zoneinfo: fusos reais, com horário de verão (biblioteca padrão, 3.9+)
#   [3] offset fixo (timezone(timedelta(...))): erra quando há horário de verão
#   [4] converter entre fusos: astimezone
# No Windows, instale antes: pip install tzdata  (o Windows não traz a base de fusos IANA)
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

SAO_PAULO = ZoneInfo("America/Sao_Paulo")
OSLO = ZoneInfo("Europe/Oslo")

# --------------------- [1] naive x aware ---------------------

ingenuo = datetime(2026, 12, 13, 12, 0)  # não sabe em que fuso está
consciente = datetime(2026, 12, 13, 12, 0, tzinfo=SAO_PAULO)

assert ingenuo.tzinfo is None and ingenuo.utcoffset() is None
assert consciente.utcoffset() == timedelta(hours=-3)
assert consciente.isoformat() == "2026-12-13T12:00:00-03:00"

# [1] Misturar os dois em comparação é erro
try:
    ingenuo < consciente
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

# --------------------- [2] [3] horário de verão ---------------------

# Oslo: +1 no inverno, +2 no verão (horário de verão europeu)
assert datetime(2026, 12, 13, 12, tzinfo=OSLO).utcoffset() == timedelta(hours=1)
assert datetime(2026, 7, 1, 12, tzinfo=OSLO).utcoffset() == timedelta(hours=2)

# [3] Offset fixo de +2 (como na aula) só acerta no verão
OSLO_FIXO = timezone(timedelta(hours=2))
inverno_fixo = datetime(2026, 12, 13, 12, tzinfo=OSLO_FIXO)
inverno_real = datetime(2026, 12, 13, 12, tzinfo=OSLO)
assert inverno_real - inverno_fixo == timedelta(hours=1)  # 1 hora de diferença no "mesmo" horário

# --------------------- [4] conversão entre fusos ---------------------

reuniao_sp = datetime(2026, 12, 13, 10, 0, tzinfo=SAO_PAULO)
reuniao_oslo = reuniao_sp.astimezone(OSLO)
reuniao_utc = reuniao_sp.astimezone(timezone.utc)

assert reuniao_oslo.hour == 14  # dezembro: SP -3, Oslo +1 -> 4 horas de diferença
assert reuniao_utc.hour == 13
assert reuniao_sp == reuniao_oslo == reuniao_utc  # mesmo instante, relógios diferentes

# [4] Boa prática: guardar em UTC e converter só para exibir
registro = datetime(2026, 12, 13, 13, 0, tzinfo=timezone.utc)
assert registro.astimezone(SAO_PAULO).strftime("%d/%m/%Y %H:%M") == "13/12/2026 10:00"

# Agora consciente (o relógio do sistema já convertido para o fuso pedido)
agora_sp = datetime.now(SAO_PAULO)
assert agora_sp.tzinfo is SAO_PAULO

# --------------------- pytz (biblioteca externa usada na aula) ---------------------
try:
    import pytz
except ImportError:
    print("pytz não instalado: comparação pulada (zoneinfo já resolve tudo acima)")
else:
    # Armadilha do pytz: passar o fuso direto em tzinfo= gera o horário "LMT" de 1914 (-03:06)
    errado = datetime(2026, 12, 13, 12, tzinfo=pytz.timezone("America/Sao_Paulo"))
    certo = pytz.timezone("America/Sao_Paulo").localize(datetime(2026, 12, 13, 12))
    assert errado.utcoffset() == timedelta(hours=-3, minutes=-6)
    assert certo.utcoffset() == timedelta(hours=-3)

print("Reunião:", reuniao_sp.strftime("%H:%M SP"), "=", reuniao_oslo.strftime("%H:%M Oslo"))
print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Reunião: 10:00 SP = 14:00 Oslo
Todos os asserts passaram.
```

Sem o `pytz` instalado, aparece também a linha `pytz não instalado: comparação pulada (zoneinfo já resolve tudo acima)`.

### 5.4 Pontos importantes

| Ponto | Detalhe |
|---|---|
| `astimezone(fuso)` | Converte para outro fuso **sem mudar o instante**. Os três horários da reunião são iguais com `==` |
| Guardar em UTC | Prática recomendada: salvar em UTC e converter para o fuso do usuário só na exibição |
| Brasil sem horário de verão | O Brasil aboliu o horário de verão em 2019, e hoje `America/Sao_Paulo` é sempre -03:00. Mesmo assim use `ZoneInfo`: a regra pode mudar, e a base IANA é atualizada |
| LMT (*Local Mean Time*) | Hora solar local usada antes da padronização dos fusos. Em São Paulo, -03:06 até 1914. É o que o `pytz` aplica quando o fuso é passado em `tzinfo=` |

---

## 6. Correções em relação ao material da DIO

As aulas do módulo 04 (repositório `trilha-python-dio`) foram lidas, e cada ponto abaixo foi testado no Python 3.13.

| Aula | Ponto | Situação | Correção |
|---|---|---|---|
| `2_timedelta.py` | `data_estimada = data_atual - timedelta(days=...)` com a mensagem "ficará pronto" | 🐞 Defeito | Subtrair dá uma data **no passado**: um carro que chegou em 13/12/2026 "ficaria pronto" em 29/10/2026. Uma previsão futura **soma** o prazo |
| `2_timedelta.py` | Três blocos `if/elif/else` quase iguais | Melhoria | Dicionário `{"P": 30, "M": 45, "G": 60}` e um único cálculo. Tipo desconhecido lança `ValueError` em vez de cair no `else` como "G" |
| `2_timedelta.py` | "ficará pronto às {data}" com prazo em dias | Detalhe | A mensagem sugere horário, mas o prazo é em dias |
| `3_strftime_strptime.py` | `mascara_ptbr = "%d/%m/%Y %a"` | ⚠️ Enganoso | `%a` depende do locale. No ambiente padrão sai `Sun`, em inglês. Para português independente do sistema, use uma tupla indexada por `weekday()` (seção 4) |
| `4_pytz.py` | Usa a biblioteca externa `pytz` | Desatualizado | Desde o Python 3.9, `zoneinfo` faz parte da biblioteca padrão e é a recomendação atual. O `pytz` ainda funciona, mas tem a armadilha do `tzinfo=` (-03:06 em vez de -03:00, testado) e exige `localize()` |
| `5_timezone.py` | Oslo como `timezone(timedelta(hours=2))` | 🐞 Defeito | Offset fixo ignora o horário de verão. Em dezembro Oslo está em +1, e o código mostra 1 hora a mais. Use `ZoneInfo("Europe/Oslo")` |

O código do início da aula (`date`, `datetime.strftime("%d/%m/%Y")`, `fromisoformat` e a subtração de datas) estava correto, e todos os asserts passaram.

---

## 7. Datas em testes de software

Datas são uma das maiores fontes de *flaky tests* (testes que passam ou falham sem mudança no código) e de defeitos de borda.

### 7.1 Problemas e soluções

| Problema | Exemplo | Solução |
|---|---|---|
| Teste depende do relógio | `assert previsao("M") == datetime(2027, 1, 27)` só passa num dia específico | **Injetar** a data: `previsao("M", chegada=CHEGADA)` |
| Só dá para testar relação | Sem injeção, sobra `assert previsao("P") > datetime.now()` | Use injeção para testar valores exatos |
| Virada de dia, mês ou ano | Teste roda às 23:59:59 e o `now()` muda no meio | Data fixa, ou ferramentas como `freezegun` / `time-machine` (bibliotecas externas que "congelam" o relógio) |
| Fuso do servidor ≠ fuso local | CI em UTC, máquina do desenvolvedor em -03:00 | Datas *aware* e comparações em UTC |
| Locale | `%a`/`%B` em inglês no CI | Não depender de locale para textos exibidos |

### 7.2 Valores-limite para datas

| Classe | Casos |
|---|---|
| Prazo | Véspera, no dia e dia seguinte do vencimento (`dias_de_atraso`) |
| Fim de mês | 28, 29, 30, 31 e o dia 1 seguinte |
| Ano bissexto | 29/02 em ano bissexto (válido) e não bissexto (inválido). Regra: divisível por 4, exceto séculos não divisíveis por 400 (1900 não é bissexto, 2000 é) |
| Virada de ano | 31/12 → 01/01 |
| Horário | 00:00, 23:59, 24:00 (inválido) |
| Horário de verão | Hora que "não existe" (o relógio pula) e hora que "existe duas vezes" (o relógio volta), em fusos com horário de verão |

---

## 8. Comparação com Java

| Python (`datetime`) | Java (`java.time`, Java 8+) |
|---|---|
| `date` | `LocalDate` |
| `time` | `LocalTime` |
| `datetime` naive | `LocalDateTime` |
| `datetime` aware | `ZonedDateTime` / `OffsetDateTime` |
| `timedelta` | `Duration` (horas, segundos) / `Period` (anos, meses, dias) |
| `ZoneInfo("America/Sao_Paulo")` | `ZoneId.of("America/Sao_Paulo")` |
| `strftime` / `strptime` | `DateTimeFormatter.ofPattern("dd/MM/yyyy")` + `format` / `parse` |
| `date.today()` | `LocalDate.now()` |
| Injetar data em testes | Injetar um `Clock` (`Clock.fixed(...)`) e usar `LocalDate.now(clock)` |
| Somar meses: não nativo (usar `dateutil.relativedelta`) | `plusMonths(1)` nativo |

Diferenças de detalhe:
- **Máscaras:** em Java, `MM` é mês e `mm` é minuto. Em Python são `%m` e `%M`.
- **Imutabilidade:** os dois tipos são imutáveis. Em Java se usa `plusDays()` e em Python `+ timedelta(days=...)`.

---

## 9. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Data | `date(2023, 7, 19)` | Imutável. Valida na criação |
| Horário | `time(8, 30)` | 0 a 23 horas |
| Data e hora | `datetime(2023, 7, 19, 8, 30)` | `.date()` / `.time()` / `combine()` |
| Duração | `timedelta(days=10)` | Sem meses e anos. Use `total_seconds()` |
| Data → texto | `strftime("%d/%m/%Y")` | `%a`/`%B` dependem do locale |
| Texto → data | `strptime(texto, "%d/%m/%Y")` | Texto inválido → `ValueError` |
| ISO 8601 | `isoformat()` / `fromisoformat()` | Padrão para APIs e bancos |
| Fuso real | `ZoneInfo("America/Sao_Paulo")` | No Windows: `pip install tzdata` |
| Naive × aware | `tzinfo=None` × `tzinfo=ZoneInfo(...)` | Não se misturam (`TypeError`) |
| Converter fuso | `astimezone(fuso)` | Mesmo instante, outro relógio |
| Testar com datas | Injetar a data atual | Evita *flaky tests* |

---

## Fontes

- Documentação de `datetime` (português): <https://docs.python.org/pt-br/3/library/datetime.html>
- Códigos de formatação de `strftime`/`strptime`: <https://docs.python.org/pt-br/3/library/datetime.html#format-codes>
- Documentação de `zoneinfo`, incluindo a nota sobre `tzdata` no Windows (português): <https://docs.python.org/pt-br/3/library/zoneinfo.html>
- Repositório de aulas da DIO, módulo "04 - Data e hora": <https://github.com/digitalinnovationone/trilha-python-dio>