# Converter data <-> texto: strftime (data -> str) e strptime (str -> data).
# Marcadores de tema nos comentários:
#   [1] strftime: formata (f de format)
#   [2] strptime: interpreta texto (p de parse)
#   [3] ISO 8601: isoformat() / fromisoformat()
#   [4] validação de entrada: texto inválido vira ValueError
#   [5] dia da semana em português sem depender do locale
# Rode: python formatacao-strftime-strptime.py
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
