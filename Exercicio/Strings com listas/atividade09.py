email = "pedro.silva@empresa.com"

nome = email.split("@")[0]
nome = nome.replace(".", " ").title()
print(nome)