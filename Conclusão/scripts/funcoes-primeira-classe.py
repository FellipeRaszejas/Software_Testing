# Funções como objetos de primeira classe: a base para entender decoradores.
# Marcadores de tema nos comentários:
#   [1] função guardada em variável (sem parênteses = o objeto; com parênteses = a chamada)
#   [2] função que RECEBE outra função (executar)
#   [3] função que DEVOLVE outra função (closure)
# Rode: python funcoes-primeira-classe.py
import io
from contextlib import redirect_stdout


def mensagem(nome):
    print("executando mensagem")
    return f"oi {nome}"


def mensagem_longa(nome):
    print("executando mensagem longa")
    return f"Olá tudo bem com você {nome}?"


# [2] funcao é um parâmetro como outro qualquer; o valor recebido é uma função
def executar(funcao, nome):
    print("executando executar")
    return funcao(nome)  # [1] aqui sim, com parênteses: chama a função recebida


# [3] criar_saudacao fabrica e devolve uma função nova
def criar_saudacao(saudacao):
    def saudar(nome):
        # saudar "lembra" de saudacao mesmo depois de criar_saudacao terminar
        return f"{saudacao}, {nome}!"

    return saudar  # [1] sem parênteses: devolve a função, não o resultado dela


# ---------------------------- Uso ----------------------------

print(executar(mensagem, "teste"))
print(executar(mensagem_longa, "raszejas"))

# --------------------------- Testes --------------------------

# [1] Sem parênteses é o objeto função; dá para guardar em outra variável
apelido = mensagem
assert apelido is mensagem
assert callable(apelido)  # callable: "pode ser chamado com ()"
assert type(mensagem).__name__ == "function"

# [2] Captura o que foi impresso para verificar a ORDEM das mensagens
saida = io.StringIO()
with redirect_stdout(saida):
    resultado = executar(mensagem, "teste")
assert resultado == "oi teste"
assert saida.getvalue().splitlines() == ["executando executar", "executando mensagem"]

# [2] Funções podem ir em listas e ser trocadas sem mudar executar()
with redirect_stdout(io.StringIO()):  # descarta os prints
    respostas = [executar(f, "Ana") for f in [mensagem, mensagem_longa]]
assert respostas == ["oi Ana", "Olá tudo bem com você Ana?"]

# [3] Cada função fabricada guarda a sua própria saudacao
bom_dia = criar_saudacao("Bom dia")
boa_noite = criar_saudacao("Boa noite")
assert bom_dia("Ana") == "Bom dia, Ana!"
assert boa_noite("Ana") == "Boa noite, Ana!"
assert bom_dia.__closure__[0].cell_contents == "Bom dia"  # onde o valor fica guardado

print("Todos os asserts passaram.")
