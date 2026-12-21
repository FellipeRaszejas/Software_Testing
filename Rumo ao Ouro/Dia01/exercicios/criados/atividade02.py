sensores = [
    ("Sala", ["20", "22"]),
    ("Forno", ["180", "erro"]),
    ("Porão", []),
    ("Horta", ["18", "20", "25"]),
]


def converter(texto):
    return float(texto)


def calcular_media(leituras):
    valores = [converter(leitura) for leitura in leituras]
    return sum(valores) / len(valores)


def gerar_linha(sensor, leituras):
    media = calcular_media(leituras)
    return f"{sensor}: {media:.1f}"


for sensor, leituras in sensores:
    print(gerar_linha(sensor, leituras))