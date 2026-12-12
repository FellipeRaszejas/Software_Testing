palindromo = input("Digite seu palíndromo: ").strip().lower()

if(palindromo[::-1] == palindromo):
    contrario = palindromo[::-1]
    print(f"A palavra {palindromo} é um palídromo. Veja: {contrario}")
else:
    print("Não é")