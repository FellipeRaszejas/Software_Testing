proposito = "worlDskILls"
print(f"Texto original: {proposito}")
print (proposito.upper())

#Tudo minusculo
proposito = "worlDskILls"
print(proposito.lower())

#Titulo com primeira letra maiscula
proposito = "worlDskILls"
print(proposito.title())

#Eliminando espaços em branco
proposito = "     worldskills      "
print(f"Texto original: {proposito}")
print(proposito.strip())
print(proposito.lstrip())
print(proposito.rstrip())

#Junções e centralizações
proposito = "worldskills"
print(f"Texto original: {proposito}")
print(proposito.center(20, "-")) #Segundo elemento opcional, se não, virá espaço em branco

print('.'.join(proposito)) #Passa letra a letra e nesse caso ele esta adicionando um ponto entre cada letra, ele pode ser utilizado no seu software para....

