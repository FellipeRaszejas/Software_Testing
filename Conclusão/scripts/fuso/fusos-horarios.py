# Fusos horários: datetime "ingênuo" x "consciente", zoneinfo e conversões.
# Marcadores de tema nos comentários:
#   [1] naive (sem fuso) x aware (com fuso)
#   [2] zoneinfo: fusos reais, com horário de verão (biblioteca padrão, 3.9+)
#   [3] offset fixo (timezone(timedelta(...))): erra quando há horário de verão
#   [4] converter entre fusos: astimezone
# No Windows, instale antes: pip install tzdata  (o Windows não traz a base de fusos IANA)
# Rode: python fusos-horarios.py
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
