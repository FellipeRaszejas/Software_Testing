cor = input("Digite a cor do semáforo (verde, amarelo ou vermelho): ").lower()
cor = cor.strip()


if(cor == "verde"):print("Passagem de Carros")
elif(cor == "amarelo"):print("Atenção! O semáforo está prestes a fechar")
elif(cor == "vermelho"):print("Passagem de Pedestres")
elif(cor != "verde" and cor != "amarelo" and cor != "vermelho"):
    print("Cor desconhecida")