
limpo = input("Digite sua mensagem: ").upper().strip()

print(f"A quantidade de letras é {len(limpo)} e a palavra está assim {'*'.join(limpo)}")


if(limpo == ""):
    print("Nada foi digitado")