# copy(): cria uma cópia rasa (shallow copy) em uma nova lista
casos = ["CT01", "CT02"]
copia = casos.copy()
copia.append("CT03")
print("Original após alterar a cópia:", casos)  # não mudou
print("Cópia:", copia)
print("É o mesmo objeto? (copia is casos):", copia is casos)

# Objetos mutáveis dentro da lista continuam compartilhados
original = [[1], 2]
copia_rasa = original.copy()
copia_rasa[0].append(9)
print("Original após alterar a sublista da cópia:", original)  # mudou
