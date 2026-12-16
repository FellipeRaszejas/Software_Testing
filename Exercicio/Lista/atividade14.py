leituras = [23.5, 24.0, -99, 23.8, -99, 25.1, 24.9]

nove = leituras.count(-99)
while(leituras.count(-99) > 0):
    leituras.remove(-99)
    
for ler in leituras:
    print(f"Temperatura registrada: {ler}°C")