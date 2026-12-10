# extend(iteravel): adiciona cada elemento do iterável ao final da lista
casos = ["CT01", "CT02"]

casos.extend(["CT03", "CT04"])
print("Após extend(['CT03', 'CT04']):", casos)

# Uma string também é iterável: cada caractere vira um item
letras = []
letras.extend("abc")
print("Após extend('abc'):", letras)
