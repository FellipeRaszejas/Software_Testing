# Os três tipos básicos do módulo datetime: date, time e datetime.
# Marcadores de tema nos comentários:
#   [1] date: só a data (ano, mês, dia)
#   [2] time: só o horário (hora, minuto, segundo, microssegundo)
#   [3] datetime: data + horário no mesmo objeto
#   [4] valores inválidos são barrados na criação (ValueError)
# Rode: python date-datetime-time.py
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
