
#current working directory (CWD). Um caminho relativo como open("cardapio.txt") é procurado no CWD, não na pasta do arquivo .py.
#O pathlib não substitui o diretório. Ele substitui o jeito antigo de montar caminhos, com os.path:
from pathlib import Path

# Obtendo o diretório onde está o arquivo Python
#Path(__file__)                  # ...\Manipulando Arquivos\cardapio.py   → o script
#Path(__file__).parent           # ...\Manipulando Arquivos               → a pasta dele
#diretorio / "cardapio.txt"      # ...\Manipulando Arquivos\cardapio.txt  → o arquivo

diretorio = Path(__file__).parent

# Construindo o caminho do arquivo
#Aqui o / não é divisão: o Path redefine esse operador para juntar caminhos, com a barra certa de cada sistema.
caminho = diretorio / "cardapio.txt"

#Abrindo o arquivo para leitura
#Só com open já estou dentro do arquivo e qualquer coisa que eu faça nesse "bloco" será feita com os dados do arquivo?
###Ele devolve um objeto arquivo, uma conexão com o disco, que fica na variável arquivo


#pra que o with: le garante que o arquivo seja fechado ao sair do bloco, mesmo se der erro no meio [1]
with open(caminho, "r", encoding="utf-8") as arquivo:
    
    #Alterar linha ou preco não muda o cardapio.txt 
    # (isso vale em qualquer modo. linha e preco são valores na memória, separados do disco. Mesmo em modo de escrita, o arquivo só muda com arquivo.write() ou equivalente.)
    #Percorrendo cada linha do arquivo
    for linha in arquivo:
        #Separando o nome do produto e do preço
        produto, preco = linha.strip().split(">")
        
        #Convertendo o preço para float
        preco = float(preco.strip())
        
        #classicando preços
        if preco > 30:
            classificacao = "ALTO"

        elif preco >= 10:
            classificacao = "MÉDIO"

        else:
            classificacao = "BAIXO"
        print(f"{produto.strip()} - R$ {preco:.2f} - {classificacao}")
            
 #[1]           
# arquivo = open(caminho, "r", encoding="utf-8") 
# try:
#     ...
# finally:
#     arquivo.close()