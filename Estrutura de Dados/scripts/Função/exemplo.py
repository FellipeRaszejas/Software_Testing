def exibir_mesagem():
    print("Primeira função em python")

def exibir_mensagem_parametro(nome):
    print(f"Olá {nome}, seja bem-vindo(a) ao curso de Python!")

def exibir_mensagem_parametro_padrao(nome="Raszejas"):
    print(f"Olá {nome}, seja bem-vindo(a) ao curso de Python!")

exibir_mesagem()
exibir_mensagem_parametro("Fellipe")
exibir_mensagem_parametro_padrao()
exibir_mensagem_parametro_padrao("Fo4r")