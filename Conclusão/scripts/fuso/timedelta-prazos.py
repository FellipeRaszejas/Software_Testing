# timedelta: duração entre dois momentos e cálculo de prazos.
# Marcadores de tema nos comentários:
#   [1] criar e somar/subtrair durações
#   [2] atributos do timedelta: days, seconds, total_seconds()
#   [3] exemplo da DIO (oficina) corrigido: prazo SOMA dias
#   [4] "agora" injetado: testes que não dependem do relógio
# Rode: python timedelta-prazos.py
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
