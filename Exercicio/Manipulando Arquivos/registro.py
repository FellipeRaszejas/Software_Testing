from pathlib import  Path

diretorio = Path(__file__).parent
caminho = diretorio / "registro.txt"
#Nunca esqueça os as arquivo para mexer/guardar/editar o arquivo
# O modo "w" apaga o conteúdo anterior quando abre o arquivo.

# O exercício exige "a" (append), que preserva os registros anteriores e adiciona novos ao final.
with open(caminho, "a", encoding="utf-8") as arquivo:
    continuar = input("Deseja inserir item: ").strip().lower()
    if(continuar == "sim"):
        while(continuar != "não" or continuar != "nao"):
            comida = input("Alimentos?: ")
            quantidade = int(input("Quantidade?: "))
            arquivo.write(f"{comida}: {quantidade}\n")
            print(f"Item adicionado: {comida} - Quantidade: {quantidade}")
            continuar = input("Deseja Continuar?: ").strip().lower()
            
    else:
        print("Arquivo fechado")
        
print("Registro finalizado!")