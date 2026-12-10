# append(item): adiciona item ao final da lista, como um único elemento
casos = ["CT01", "CT02"]

casos.append("CT03")
print("Após append('CT03'):", casos)

# Se passar uma lista, ela entra inteira, como sublista
casos.append(["CT04", "CT05"])
print("Após append(['CT04', 'CT05']):", casos)
