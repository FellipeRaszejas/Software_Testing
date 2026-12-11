
valor = int(input("Digite o valor de segurança: "))

if(valor < -7 ):
    print("abaixo")
elif(valor > 13):
    print("acima dos limites")
elif(valor >= -7 and valor < 13):
    print("seguro")
elif(valor == 13):
    print("zona segura")