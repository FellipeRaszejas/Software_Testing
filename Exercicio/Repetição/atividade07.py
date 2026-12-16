ano_inicial = int(input("Digite o ano inicial: "))
ano_final = int(input("Digite o ano final: "))
ano = ano_final
while(ano_final != ano_inicial):
    
    ano -= 1
    if(ano_final % 4 == 0.5):
        ano_final -=1
        print(f"Em {ano_final} teve copa")
        
    
    