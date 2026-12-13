# Decorador que recebe os PRÓPRIOS parâmetros: @tentar_novamente(vezes=3)
# Uso em testes: repetir uma operação instável (ex.: rede) antes de desistir.
# Marcadores de tema nos comentários:
#   [1] camada 1: recebe a configuração e devolve o decorador
#   [2] camada 2: o decorador de sempre (recebe a função)
#   [3] camada 3: o envelope (roda a cada chamada)
# Rode: python decorador-com-parametros.py
import functools


def tentar_novamente(vezes=3, excecao=ConnectionError):  # [1]
    def decorador(funcao):  # [2]
        @functools.wraps(funcao)
        def envelope(*args, **kwargs):  # [3]
            for tentativa in range(1, vezes + 1):
                try:
                    return funcao(*args, **kwargs)
                except excecao:
                    if tentativa == vezes:
                        raise  # última tentativa: deixa o erro original subir
            # nunca chega aqui: ou retornou, ou relançou o erro

        return envelope

    return decorador


# Simula um serviço que falha nas primeiras chamadas
class ServicoInstavel:
    def __init__(self, falhas_antes_de_funcionar):
        self.falhas_restantes = falhas_antes_de_funcionar
        self.chamadas = 0

    def consultar(self):
        self.chamadas += 1
        if self.falhas_restantes > 0:
            self.falhas_restantes -= 1
            raise ConnectionError("serviço indisponível")
        return "200 OK"


# ---------------------------- Uso ----------------------------

servico = ServicoInstavel(falhas_antes_de_funcionar=2)


# [1] Os parênteses em @tentar_novamente(...) EXECUTAM a camada 1,
#     que devolve o decorador; só então o decorador recebe a função
@tentar_novamente(vezes=3)
def buscar_status():
    return servico.consultar()


print(buscar_status(), "após", servico.chamadas, "chamadas")

# --------------------------- Testes --------------------------

# Falhou 2 vezes e funcionou na 3ª
assert servico.chamadas == 3

# Se falhar mais vezes do que o limite, o erro original sobe
servico_ruim = ServicoInstavel(falhas_antes_de_funcionar=5)


@tentar_novamente(vezes=2)
def buscar_ruim():
    return servico_ruim.consultar()


try:
    buscar_ruim()
    raise AssertionError("deveria ter lançado ConnectionError")
except ConnectionError:
    pass
assert servico_ruim.chamadas == 2  # parou no limite

# Exceção diferente da configurada NÃO é repetida
contador = {"chamadas": 0}


@tentar_novamente(vezes=3)
def dividir_por_zero():
    contador["chamadas"] += 1
    return 1 / 0


try:
    dividir_por_zero()
except ZeroDivisionError:
    pass
assert contador["chamadas"] == 1

# [1] O @ com parâmetros é o mesmo que duas chamadas encadeadas
def consultar_ok():
    return "OK"


manual = tentar_novamente(vezes=3)(consultar_ok)
assert manual() == "OK" and manual.__name__ == "consultar_ok"

print("Todos os asserts passaram.")
