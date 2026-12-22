#é mais facíl validar se um caracter é ilegal se ele estiver em uma lista do que se não se pode utilizar
CARACTERES_ILEGAIS = ["/", "*", "\\", ":", "?", '"', "<", ">", "|"]


#função exata pedida
def validar_nome_pasta(nome):

    # [1] Remove os espaços laterais do nome da pasta e confere se ele é vazio
    #Não tem problema utilizar if else dentro das exception
    #correção: É o contrário: o raise está dentro do if. E não há else, porque o raise já encerra a função
    if nome.strip() == "":
        raise ValueError("Folder name cannot be empty")

    # [2] Se a quantidade de caracter é maior ou igual ao limite
    if len(nome) >= 255:
        raise ValueError("Folder name too long")

    # [3] Contém algum caractere proibido
    #Passa por valor dentro do array de caracteres que não pode ter
    for caractere in CARACTERES_ILEGAIS:
        #e se o caracter estiver em nome lança o erro
        if caractere in nome:
            raise ValueError("Folder name contains illegal characters")

    # [4] Passou por todas as barreiras
    return nome


#Por que try e except ficaram separados do raise?
#raise - A função:	"Isso está errado, e eu paro aqui"
#try/except	- Quem chama a função	"Se der errado, eu decido o que fazer"


#A função sabe detectar o problema, mas não sabe como você quer reagir. E cada lugar reage de um jeito:
if __name__ == "__main__":
    print(validar_nome_pasta("Document"))

    try:
        validar_nome_pasta("a/b")
    except ValueError as e:
        print(f"Erro: {e}")