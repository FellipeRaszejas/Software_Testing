# timedelta: Durações em Python

Este guia aprofunda o `timedelta`, a classe do módulo `datetime` que representa **durações**. Ele explica a diferença entre um instante e uma duração, como o valor é guardado por dentro, como converter unidades e onde estão as armadilhas: valores negativos, meses e horário de verão. Uma visão geral do módulo está no guia [Datas e Horas](datas-e-horas.md).

## Sumário

1. [Nome correto](#1-nome-correto)
2. [Ideia central: instante × duração](#2-ideia-central-instante--duração)
3. [Como o timedelta guarda o valor](#3-como-o-timedelta-guarda-o-valor)
4. [Converter para horas, minutos e outras unidades](#4-converter-para-horas-minutos-e-outras-unidades)
5. [O que o timedelta não faz](#5-o-que-o-timedelta-não-faz)
6. [timedelta em testes de software](#6-timedelta-em-testes-de-software)
7. [Comparação com Java](#7-comparação-com-java)
8. [Tabela-resumo](#8-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13.

---

## 1. Nome correto

O nome da classe é **`timedelta`** (`from datetime import timedelta`). "deltaTime" é um termo de engines de jogo, como o `Time.deltaTime` da Unity, que dá o tempo em segundos entre um frame e o seguinte. A ideia é parecida (uma diferença de tempo), mas no Python o nome e o tipo são outros.

---

## 2. Ideia central: instante × duração

Na física, **posição** e **deslocamento** são coisas diferentes. O módulo `datetime` separa o tempo da mesma forma:

| Física | Python | Representa | Exemplo |
|---|---|---|---|
| Instante t₁, t₂ | `date` / `datetime` | Um **ponto** na linha do tempo | 13/12/2026 às 9h |
| Δt = t₂ − t₁ | `timedelta` | Uma **duração**, sem posição na linha do tempo | 45 dias |

**Exemplo cotidiano:** "o voo sai às 14h" é um instante. "O voo dura 3 horas" é uma duração. Somando os dois, você chega a outro instante: o pouso às 17h.

### 2.1 Regras das operações

As operações seguem a mesma lógica de pontos e vetores na física:

| Operação | Resultado | Exemplo |
|---|---|---|
| instante − instante | duração | `datetime(2026, 12, 13, 17, 30) - datetime(2026, 12, 13, 8, 0)` → `9:30:00` |
| instante ± duração | instante | `date(2023, 7, 19) + timedelta(days=10)` → `2023-07-29` |
| duração ± duração | duração | `timedelta(hours=2) + timedelta(minutes=30)` → `2:30:00` |
| instante + instante | **erro** | `date(...) + date(...)` → `TypeError: unsupported operand type(s) for +` |

Somar dois instantes não faz sentido, do mesmo jeito que "13/12 + 25/12" não é uma data. Com essa tabela memorizada, o resto do `timedelta` fica previsível.

```python
from datetime import date, datetime, timedelta

entrada = datetime(2026, 12, 13, 8, 0)
saida = datetime(2026, 12, 13, 17, 30)

jornada = saida - entrada                       # instante − instante = duração
assert jornada == timedelta(hours=9, minutes=30)

assert entrada + jornada == saida               # instante + duração = instante
assert date(2023, 12, 31) + timedelta(days=1) == date(2024, 1, 1)  # vira mês e ano sozinho
```

---

## 3. Como o timedelta guarda o valor

### 3.1 Muitas unidades na entrada, três atributos por dentro

O construtor aceita `weeks`, `days`, `hours`, `minutes`, `seconds`, `milliseconds` e `microseconds`, todas opcionais e combináveis. Internamente, porém, o `timedelta` guarda **apenas três números**, sempre **normalizados** (ajustados para ficar dentro das faixas abaixo):

| Atributo | Faixa permitida |
|---|---|
| `days` | −999.999.999 a 999.999.999 (pode ser negativo) |
| `seconds` | 0 a 86.399 (menos de um dia, **nunca negativo**) |
| `microseconds` | 0 a 999.999 |

```python
t = timedelta(weeks=1, days=2, hours=3, minutes=4, seconds=5, milliseconds=6)

assert t.days == 9                  # 1 semana + 2 dias
assert t.seconds == 11_045          # 3h04min05s = 3×3600 + 4×60 + 5
assert t.microseconds == 6_000      # 6 milissegundos

assert timedelta(seconds=90_000) == timedelta(days=1, seconds=3_600)  # passou de 1 dia: vira days
```

Limites da classe:

| Constante | Valor |
|---|---|
| `timedelta.min` | `-999999999 days, 0:00:00` |
| `timedelta.max` | `999999999 days, 23:59:59.999999` |
| `timedelta.resolution` | `0:00:00.000001` (1 microssegundo) |

### 3.2 Três consequências da normalização

**1. `.seconds` não é o total de segundos.** É só a parte que sobra além dos dias.

```python
assert timedelta(days=2).seconds == 0                  # nada sobra além dos 2 dias
assert timedelta(days=2).total_seconds() == 172_800.0  # o total de verdade
```

| Atributo / método | Devolve | Uso |
|---|---|---|
| `.days` | Dias inteiros | Prazos em dias |
| `.seconds` | Segundos **além** dos dias (0 a 86.399) | Raramente útil sozinho |
| `.total_seconds()` | Duração **inteira** em segundos (`float`) | Comparações, medidas e conversões |

**2. Uma duração negativa tem representação estranha.** Como `seconds` nunca é negativo, "menos 1 minuto" vira "menos 1 dia mais 23h59":

```python
menos_um_minuto = timedelta(minutes=-1)

assert (menos_um_minuto.days, menos_um_minuto.seconds) == (-1, 86_340)
assert str(menos_um_minuto) == "-1 day, 23:59:00"
assert menos_um_minuto.total_seconds() == -60.0   # o valor está certo
```

O valor está correto. Só a forma de exibição confunde. Para ler ou comparar, use `total_seconds()`.

**3. A precisão máxima é de 1 microssegundo.** Frações menores são arredondadas, e o empate vai para o número **par** (*round half to even*, o mesmo critério do `round()` do Python):

| Entrada | Guardado |
|---|---|
| `timedelta(seconds=0.1)` | 100.000 µs |
| `timedelta(microseconds=0.4)` | 0 |
| `timedelta(microseconds=1.5)` | 2 µs |
| `timedelta(microseconds=2.5)` | 2 µs (empate → par) |

---

## 4. Converter para horas, minutos e outras unidades

O `timedelta` **não tem** `.hours` nem `.minutes`. O jeito idiomático de converter é **dividir um `timedelta` por outro**, como na física: horas = Δt ÷ 1 h.

```python
jornada = timedelta(hours=9, minutes=30)

assert jornada / timedelta(hours=1) == 9.5                    # horas, como float
assert jornada // timedelta(hours=1) == 9                     # horas inteiras
assert jornada % timedelta(hours=1) == timedelta(minutes=30)  # o que sobra
assert divmod(jornada, timedelta(hours=1)) == (9, timedelta(minutes=30))
assert jornada / timedelta(minutes=1) == 570                  # em minutos
```

| Operação | Tipo do resultado | Exemplo com `jornada = 9:30:00` |
|---|---|---|
| `td / timedelta(...)` | `float` | `9.5` horas |
| `td // timedelta(...)` | `int` | `9` horas inteiras |
| `td % timedelta(...)` | `timedelta` | `0:30:00` |
| `divmod(td, timedelta(...))` | `(int, timedelta)` | `(9, 0:30:00)` |
| `td * 2` | `timedelta` | `19:00:00` |
| `td / 2` | `timedelta` | `4:45:00` |
| `-td` | `timedelta` | `-1 day, 14:30:00` (= −9h30) |
| `abs(td)` | `timedelta` | Sempre positivo, sem importar a ordem da subtração |

### 4.1 Outras operações úteis

```python
pausas = [timedelta(minutes=15), timedelta(hours=1), timedelta(minutes=15)]
assert sum(pausas, timedelta()) == timedelta(hours=1, minutes=30)

assert timedelta(hours=24) == timedelta(days=1)   # comparação por valor
assert max(pausas) == timedelta(hours=1)          # ordena como número
assert not timedelta(0)                           # duração zero é "falsa" num if
```

| Ponto | Detalhe |
|---|---|
| `sum(lista, timedelta())` | O segundo argumento é obrigatório: `sum` começa do número `0`, e `0 + timedelta` lança `TypeError` |
| Comparação | `timedelta(hours=24) == timedelta(days=1)` é `True`, porque o valor é o mesmo após a normalização |
| `bool(timedelta(0))` | `False`. Em `if duracao:` uma duração zero não entra |

---

## 5. O que o timedelta não faz

### 5.1 Meses e anos

```python
timedelta(months=1)   # TypeError: __new__() got an unexpected keyword argument 'months'
```

**Motivo:** o `timedelta` só guarda quantidades **exatas** (dias, segundos, microssegundos). Um mês tem de 28 a 31 dias, e um ano tem 365 ou 366. "Mais um mês" depende do ponto de partida e por isso não é uma duração fixa.

| Necessidade | Solução |
|---|---|
| "30 dias depois" | `data + timedelta(days=30)` (exato) |
| "Mesmo dia no mês seguinte" | `dateutil.relativedelta(months=1)` (biblioteca externa `python-dateutil`), ou `replace(month=...)` tratando dias como 31/01 → 28 ou 29/02 |

Em requisitos, "prazo de 30 dias" e "prazo de 1 mês" são regras **diferentes**. Vale confirmar qual das duas o sistema deve seguir.

### 5.2 Horário de verão: a soma segue o relógio de parede

Este é o comportamento mais sutil. Quando os horários têm fuso (`tzinfo`), a soma e a subtração **dentro do mesmo fuso** seguem o **relógio local**, e não o tempo realmente decorrido.

Em 29/03/2026, Oslo passou de +01:00 para +02:00 (início do horário de verão europeu):

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

oslo = ZoneInfo("Europe/Oslo")
sabado = datetime(2026, 3, 28, 12, tzinfo=oslo)   # 12:00 +01:00
domingo = sabado + timedelta(days=1)               # 12:00 +02:00

assert domingo - sabado == timedelta(days=1)       # pelo relógio: 1 dia
real = domingo.astimezone(timezone.utc) - sabado.astimezone(timezone.utc)
assert real == timedelta(hours=23)                 # tempo realmente decorrido: 23 h
```

| Cálculo | Resultado | Quando usar |
|---|---|---|
| Subtração no mesmo fuso | Diferença de **relógio** (1 dia) | Regras de calendário ("mesmo horário amanhã") |
| Subtração após converter para UTC | Tempo **decorrido** (23 h) | Medições: SLA, timeout, cobrança por hora, tempo de execução |

> No Windows, `ZoneInfo` exige `pip install tzdata`. Mais detalhes no guia [Datas e Horas](datas-e-horas.md#5-fusos-horários).

---

## 6. timedelta em testes de software

### 6.1 Usos comuns

| Uso | Exemplo |
|---|---|
| Prazos e vencimentos | `vencimento = emissao + timedelta(days=30)` |
| Dias de atraso | `max(0, (pagamento - vencimento).days)` |
| Expiração de token ou sessão | `expirou = agora - criado_em > timedelta(minutes=15)` |
| Tolerância em comparações | `abs(obtido - esperado) <= timedelta(seconds=1)` |
| Tempo de resposta (desempenho) | `assert fim - inicio < timedelta(milliseconds=500)` |
| Gerar massa de datas | `[inicio + timedelta(days=n) for n in range(30)]` |

### 6.2 Tolerância: comparar horários que não são exatos

Quando o sistema grava o próprio horário (`datetime.now()`), o teste não sabe o valor exato. Em vez de comparar com `==`, compare a **distância** entre os dois:

```python
from datetime import datetime, timedelta

antes = datetime.now()
registro_criado_em = datetime.now()   # simula o horário gravado pelo sistema
assert abs(registro_criado_em - antes) <= timedelta(seconds=1)
```

A melhor solução continua sendo **injetar** o horário no código testado (parâmetro `agora=`), como no guia [Datas e Horas](datas-e-horas.md#7-datas-em-testes-de-software). A tolerância é a alternativa quando não dá para mudar o código.

### 6.3 Valores-limite com timedelta

Para uma regra como "a sessão expira após 15 minutos":

| Caso | Duração | Esperado |
|---|---|---|
| Logo abaixo do limite | `timedelta(minutes=14, seconds=59)` | Válida |
| Exatamente no limite | `timedelta(minutes=15)` | Depende do requisito (`>` ou `>=`?) |
| Logo acima do limite | `timedelta(minutes=15, seconds=1)` | Expirada |
| Duração zero | `timedelta(0)` | Válida |
| Duração negativa (relógio voltou, dados corrompidos) | `timedelta(minutes=-1)` | Definir o comportamento: erro ou válida |

O caso "exatamente no limite" é onde mais aparecem defeitos de `>` trocado por `>=`. Se o requisito não disser, é um ponto para perguntar.

---

## 7. Comparação com Java

| Python | Java (`java.time`) |
|---|---|
| `timedelta` (dias, segundos, microssegundos) | `Duration` (segundos + nanossegundos) |
| Não suporta meses/anos | `Period` (anos, meses, dias), separado de `Duration` |
| `b - a` | `Duration.between(a, b)` |
| `td / timedelta(hours=1)` | `duration.toHours()` / `duration.toMinutes()` |
| `td.total_seconds()` | `duration.getSeconds()` / `duration.toMillis()` |
| `data + timedelta(days=30)` | `data.plusDays(30)` |
| `relativedelta(months=1)` (biblioteca externa) | `data.plusMonths(1)` (nativo) |
| Precisão: microssegundo | Precisão: nanossegundo |

A diferença de projeto é que o Java separa explicitamente **duração exata** (`Duration`) de **período de calendário** (`Period`). O Python nativo só tem a primeira.

---

## 8. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Duração | `timedelta(days=…, hours=…, …)` | Sem posição na linha do tempo |
| Instante − instante | `datetime - datetime` | Resulta em `timedelta` |
| Instante ± duração | `datetime + timedelta` | Resulta em instante |
| Armazenamento interno | `days`, `seconds`, `microseconds` | Sempre normalizado |
| Total em segundos | `.total_seconds()` | `.seconds` é só a sobra |
| Converter unidade | `td / timedelta(hours=1)` | Não existe `.hours` |
| Duração negativa | `days` negativo, `seconds` positivo | Leia com `total_seconds()` |
| Meses e anos | Não suportado | `dateutil.relativedelta` |
| Horário de verão | Soma no mesmo fuso segue o relógio local | Tempo decorrido: converta para UTC |
| Testes | Tolerância com `abs(a - b) <= timedelta(...)` | Melhor ainda: injetar o horário |

---

## Fontes

- Documentação de `timedelta` (português): <https://docs.python.org/pt-br/3/library/datetime.html#timedelta-objects>
- Aritmética com datetimes conscientes de fuso: <https://docs.python.org/pt-br/3/library/datetime.html#datetime-objects>
- `dateutil.relativedelta`: <https://dateutil.readthedocs.io/en/stable/relativedelta.html>