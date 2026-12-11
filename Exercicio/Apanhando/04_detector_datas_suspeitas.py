
dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))

meses = (  "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")

if mes < 1 or mes > 12:
    print("Mês inválido")

elif dia < 1:
    print("Dia inválido")

else:
    nome_mes = meses[mes - 1]

    if mes == 2:
        if dia > 29:
            print(f"Dia inválido para {nome_mes}")
        else:
                        print(f"{dia}/{mes}/2026")


    elif mes in (4, 6, 9, 11):
        if dia > 30:
            print(f"Dia inválido para {nome_mes}")
        else:
                        print(f"{dia}/{mes}/2026")


    else:
        if dia > 31:
            print(f"Dia inválido para {nome_mes}")
        else:
            print(f"{dia}/{mes}/2026")
