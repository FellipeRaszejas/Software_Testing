palavra = input("Digite uma palavra: ").lower().strip()
#Criação de um tuple
#Erro na produção, adicionar tratamento de strings em tuple
vogais = ("a","e","o","i","u")


contador = 0
for letra in palavra:
    for vogal in vogais:
        if(letra == vogal):
            contador += 1
            
print(f"A quantidade de Vogal é {contador}")
print(f"A quantidade de caracteres é {len(palavra)}")