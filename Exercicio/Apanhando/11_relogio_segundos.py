segundos = int(input("Digite uma quantidade de segundos: "))

sobra_minuto = segundos % 60
minutos = segundos // 60

horas = minutos /60
sobra_hora = minutos % 60
dias = sobra_hora % 24
total = (segundos - (sobra_minuto*60) - (sobra_hora*60*60) - (dias*60*60*24))
if (segundos < 0):
    print("Negativos não são permitidos")



print(f"{dias}D {sobra_hora}H {sobra_minuto}M {total}S")
