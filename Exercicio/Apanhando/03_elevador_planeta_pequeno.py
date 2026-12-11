peso = float(input("Seu peso é adequado?: "))
altura = int(input("Seu altura é adequado (em centrimetros)?: "))
tamanho = altura/100
autorizacao = input("Possui autorização? (s/n): ").lower()

if(peso > 120):
    print("Você não está apto a entrar no elevador, pois seu peso é maior que 120kg")
elif(tamanho > 2.10 or tamanho < 1.20):
        print("Você não está apto a entrar no elevador, pois sua altura não é adequada")
#Não lembro disso. onde foi: autorizacao = input("Possui autorização? (s/n): ").lower(). Pesquise e explique em comentarios nessa atividade e referencia a aula
elif(autorizacao == "s"):
    print("Acesso liberado")
else:
    print("Acesso negado")

