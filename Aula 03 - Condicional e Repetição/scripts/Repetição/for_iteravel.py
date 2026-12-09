texto = input("Digite um texto: ")
Vogais = "AEIOU"

# iterável
for letra in texto:
    if letra.upper() in Vogais:
        print(f"{letra} é uma vogal")
    else:
        print(f"{letra} não é uma vogal")
