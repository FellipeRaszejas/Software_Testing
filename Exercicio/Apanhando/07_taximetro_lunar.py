bandeirada = float(4.50)
tarifa = float(input("Digite a tarifa do taxímetro: "))
km = float(input("Digite a quantidade de km percorridos: "))
paga = km * tarifa + bandeirada
if(km > 30):
    add = (20*paga)/100
    print(f"Você deve pagar R$ {paga:.2f} reais mais R$ {add:.2f} reais por passar dos 30km, totalizando R$ {paga+add:.2f} reais")
    
else:
    print(f"Você deve pagar R$ {paga:.2f} reais")