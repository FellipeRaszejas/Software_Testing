# definindo classe
class Computador:
    # definindo construtor
    def __init__(self, cor, modelo, ano, valor, ligado=False, volume=50):
        # atributos
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.volume = volume

        # estado VS metodo [1]
        # pc.ligado é um atributo que guarda se a máquina está ligada ou não[1]
        # Ele pode ser ligado e desligado, sendo algo mutavel (pode sofrer alterações)[1]
        self.ligado = ligado

    # metodos
    # é o método que muda esse estado para True.[1]
    def ligar(self):
        self.ligado = True
        print("tururu")

    def desligar(self):
        self.ligado = False
        print("tununu")

    def destruir(self):
        self.ligado = False
        print("estou me autodestruindo")

    def _ajustar_volume(self, novo_volume):
        # aqui[2]
        if 0 <= novo_volume <= 100:
            self.volume = novo_volume
            print(f"Volume ajustado para {self.volume}")
        else:
            print("Volume inválido")

    # __str__ com self.__class__.__name__ e self.__dict__ em Computador
    # Exemplo 1 — Inspecionando um notebook: print(notebook) exibe Computador: cor=Cinza, modelo=Lenovo, ano=2023, valor=4200, ligado=True, volume=50.
    # Exemplo 2 — Inspecionando um desktop após alteração: ao mudar desktop.valor = 3800, print(desktop) já reflete o valor atualizado automaticamente via self.__dict__.
    def __str__(self):
        campos = ", ".join([f"{chave}={valor}" for chave, valor in self.__dict__.items()])
        return f"{self.__class__.__name__}: {campos}"


# Atributo (Estado) VS Método (Ação)
# pc1.ligar() é um atalho para Computador.ligar(pc1)
pc1 = Computador("Preto", "Acer", 2022, 5000)

assert pc1.ligado is False
assert pc1.valor == 5000

pc1.ligar()
assert pc1.ligado is True

pc1.desligar()
assert pc1.ligado is False

# parte 02
pc1 = Computador("Preto", "Acer", 2022, 5000)
pc2 = Computador("Prata", "Dell", 2024, 6500)

Computador.ligar(pc1)
assert pc1.ligado is True
assert pc2.ligado is False  # pc2 continua intacto

Computador.destruir(pc2)
assert pc2.ligado is False

# Convenção com _ e Parâmetros em Métodos de Instância
pc = Computador("Preto", "Asus", 2023, 4800, volume=40)

# recebe self e 80, atualizando self.volume para 80
pc._ajustar_volume(80)
assert pc.volume == 80

# rejeita o valor e mantém o self.volume anterior em vez de quebrar o estado do computador.
# Onde foi definido o limite: O limite foi definido dentro do método _ajustar_volume, na linha do if: [2]
pc._ajustar_volume(150)
assert pc.volume == 80

# Visualização via __str__ antes e depois de alterar atributo
notebook = Computador("Cinza", "Lenovo", 2023, 4200, ligado=True)
print(notebook)

notebook.valor = 3800
print(notebook)