# Herança e Polimorfismo em Python

Este guia mostra o que é polimorfismo, como ele funciona junto com herança em Python e como testar um comportamento polimórfico. Ele traz comparações com Java, uma versão testável com `assert` e o polimorfismo sem herança (duck typing).

## Sumário

1. [O que é polimorfismo](#1-o-que-é-polimorfismo)
2. [Polimorfismo com herança: do Ponto A ao Ponto B](#2-polimorfismo-com-herança-do-ponto-a-ao-ponto-b)
3. [Correção das anotações da aula](#3-correção-das-anotações-da-aula)
4. [Versão testável: retorno, classe abstrata e assert](#4-versão-testável-retorno-classe-abstrata-e-assert)
5. [Polimorfismo sem herança: duck typing](#5-polimorfismo-sem-herança-duck-typing)
6. [Comparação com Java](#6-comparação-com-java)
7. [Polimorfismo em testes de software](#7-polimorfismo-em-testes-de-software)
8. [Tabela-resumo](#8-tabela-resumo)

---

## 1. O que é polimorfismo

**Polimorfismo** (do grego *poli* = muitas, *morphé* = formas) é a capacidade de **uma mesma chamada** (mesmo nome de método, mesma interface) produzir **comportamentos diferentes**, de acordo com o tipo do objeto que a recebe.

**Exemplo cotidiano:** o botão "Pagar" de um caixa de supermercado. O operador sempre aperta o mesmo botão, mas o que acontece depende do meio de pagamento: no cartão, a máquina pede a senha; no Pix, aparece um QR Code; no dinheiro, a gaveta abre. É um comando com três comportamentos.

Termos usados no guia:

| Termo | Significado |
|---|---|
| Superclasse (classe pai) | Classe que define o que é comum. Ex.: `Animal` |
| Subclasse (classe filha) | Classe que herda da superclasse e especializa. Ex.: `Gato(Animal)` |
| Sobrescrita (*override*) | Subclasse redefine um método com o mesmo nome do método da classe pai |
| Interface (em sentido amplo) | Conjunto de métodos que o código chamador espera que o objeto tenha |
| Despacho dinâmico (*dynamic dispatch*) | Decisão, em tempo de execução, de qual versão do método executar |

---

## 2. Polimorfismo com herança: do Ponto A ao Ponto B

A ideia da aula: vários animais precisam ir do Ponto A ao Ponto B. Todos recebem o mesmo comando, `locomover()`, mas cada um se desloca do seu jeito: o pássaro voa, o gato anda e o peixe nada.

<p align="center">
  <img src="imagens/polimorfismo-animais-ponto-a-ponto-b.jpg" alt="Ilustração de um pássaro voando, um gato andando e um peixe nadando do Ponto A ao Ponto B, cada um com sua classe e seu método locomover" width="80%">
</p>

*Ilustração gerada por IA. Os blocos usam `classe` como pseudocódigo; em Python a palavra-chave é `class`.*

### 2.1 Código

Arquivo: [`polimorfismo-animais.py`](polimorfismo-animais.py)

```python
class Animal:
    """Classe pai (superclasse): guarda o que é comum a todos os animais."""

    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def locomover(self):
        pass  # Cada filho resolve o seu!


class Passaro(Animal):
    def locomover(self):  # sobrescreve (override) o método da classe pai
        print("Voando batendo asas!")


class Gato(Animal):
    def locomover(self):
        print("Andando sobre 4 patas!")


class Peixe(Animal):
    def locomover(self):
        print("Nadando mexendo nadadeiras!")


passaro = Passaro("Piu", "canário")
gato = Gato("Mingau", "gato doméstico")
peixe = Peixe("Nemo", "peixe-palhaço")

for animal in [passaro, gato, peixe]:
    animal.locomover()  # Voa, anda, nada!
```

> **Nota:** a ilustração mostra só os métodos. Para o código rodar, foram acrescentados o `__init__` de `Animal` (com os atributos `nome` e `especie` citados no quadro) e a criação dos objetos `passaro`, `gato` e `peixe`.

### 2.2 Explicação

1. `Animal` define os atributos comuns (`nome`, `especie`) e declara o método `locomover()`.
2. `Passaro`, `Gato` e `Peixe` herdam de `Animal` (`class Gato(Animal)`) e **sobrescrevem** `locomover()`.
3. O laço `for` trata todos como "um animal". Ele não testa o tipo com `if`. Em cada volta, o Python procura `locomover` primeiro na classe do objeto e executa a versão dela.

**Saída esperada:**

```text
Voando batendo asas!
Andando sobre 4 patas!
Nadando mexendo nadadeiras!
```

### 2.3 Sem polimorfismo × com polimorfismo

Sem polimorfismo, o código chamador precisaria conhecer todos os tipos:

```python
# Evite: cada novo animal obriga a mexer neste if
for animal in animais:
    if isinstance(animal, Passaro):
        print("Voando batendo asas!")
    elif isinstance(animal, Gato):
        print("Andando sobre 4 patas!")
    elif isinstance(animal, Peixe):
        print("Nadando mexendo nadadeiras!")
```

| Aspecto | Cadeia de `if/elif` por tipo | Polimorfismo |
|---|---|---|
| Adicionar um `Cavalo` | Alterar todo `if` espalhado pelo código | Criar `class Cavalo(Animal)` com seu `locomover()` |
| Onde fica o comportamento | No código chamador | Na própria classe |
| Risco de esquecer um caso | Alto | Baixo (e zero com classe abstrata, ver seção 4) |
| Princípio relacionado | — | Aberto/Fechado (*Open/Closed*, o "O" do SOLID) |

---

## 3. Correção das anotações da aula

| Anotação original | Ajuste | Motivo |
|---|---|---|
| "herença", "difrentes", "metodo", "passaros" | herança, diferentes, método, pássaros | Ortografia |
| "recebendo diferentes tipos de informações e trabalhando de diferentes formas" | "uma mesma chamada que se comporta de formas diferentes conforme o tipo do objeto" | O ponto central não é *receber informações diferentes*, e sim *o mesmo método ter implementações diferentes*. Receber parâmetros de tipos variados é outra coisa (ver tabela abaixo) |
| "o método locomoção" | `locomover()` | Métodos representam ações, por isso o nome é um verbo. O nome no código é `locomover` |
| "o método ... recebe diferentes tipos de informação" | Quem lida com tipos diferentes é o **código chamador** (o `for`), que recebe objetos de classes diferentes. O método `locomover()` não recebe nada além de `self` | Evita confundir polimorfismo com parâmetros genéricos |
| `pass  # Cada filho resolve o seu` (na ilustração) | Funciona, mas uma subclasse que esquecer de sobrescrever executa `pass` e falha **em silêncio** (retorna `None`) | Melhor usar classe abstrata (`ABC` + `@abstractmethod`), ver seção 4 |

Para não misturar conceitos:

| Conceito | O que varia | Exemplo |
|---|---|---|
| Polimorfismo por sobrescrita | A classe do objeto | `gato.locomover()` × `peixe.locomover()` |
| Parâmetros de tipos variados | O argumento passado | `len("abc")`, `len([1, 2])` |
| Sobrecarga (*overloading*) | A assinatura do método (quantidade e tipo dos parâmetros) | Existe em Java. Em Python, um segundo `def` com o mesmo nome **substitui** o primeiro |

---

## 4. Versão testável: retorno, classe abstrata e assert

O exemplo da seção 2 imprime com `print()`. Isso dificulta o teste, porque não existe valor de retorno para comparar. Na versão testável há duas mudanças:

1. `locomover()` **retorna** a string.
2. `Animal` vira **classe abstrata**: herda de `ABC` e marca `locomover()` com `@abstractmethod`. Uma subclasse que não implementar o método não pode ser instanciada.

Arquivo: [`polimorfismo-animais-testavel.py`](polimorfismo-animais-testavel.py)

```python
from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    @abstractmethod
    def locomover(self) -> str:
        """Contrato: toda subclasse deve dizer como se locomove."""

    def ir_de_a_para_b(self) -> str:
        # Método da classe pai que usa o método polimórfico.
        return f"{self.nome} vai do Ponto A ao Ponto B: {self.locomover()}"


class Passaro(Animal):
    def locomover(self) -> str:
        return "Voando batendo asas!"


class Gato(Animal):
    def locomover(self) -> str:
        return "Andando sobre 4 patas!"


class Peixe(Animal):
    def locomover(self) -> str:
        return "Nadando mexendo nadadeiras!"


class Cobra(Animal):
    pass  # esqueceu de implementar locomover()


animais = [Passaro("Piu", "canário"), Gato("Mingau", "gato"), Peixe("Nemo", "palhaço")]

# 1. Mesmo comando, resultados diferentes
resultados = [a.locomover() for a in animais]
assert resultados == [
    "Voando batendo asas!",
    "Andando sobre 4 patas!",
    "Nadando mexendo nadadeiras!",
]

# 2. Todos são Animal (herança) -> podem ir na mesma lista
assert all(isinstance(a, Animal) for a in animais)

# 3. Método da classe pai chama a versão do filho
assert animais[1].ir_de_a_para_b() == "Mingau vai do Ponto A ao Ponto B: Andando sobre 4 patas!"

# 4. Classe abstrata não pode ser instanciada
try:
    Animal("Genérico", "?")
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    print("Animal:", erro)

# 5. Subclasse que não cumpre o contrato também não
try:
    Cobra("Kaa", "píton")
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    print("Cobra:", erro)

for a in animais:
    print(a.ir_de_a_para_b())

print("Todos os asserts passaram.")
```

**Saída esperada** (Python 3.13):

```text
Animal: Can't instantiate abstract class Animal without an implementation for abstract method 'locomover'
Cobra: Can't instantiate abstract class Cobra without an implementation for abstract method 'locomover'
Piu vai do Ponto A ao Ponto B: Voando batendo asas!
Mingau vai do Ponto A ao Ponto B: Andando sobre 4 patas!
Nemo vai do Ponto A ao Ponto B: Nadando mexendo nadadeiras!
Todos os asserts passaram.
```

> O texto da mensagem de `TypeError` muda entre versões do Python. O tipo da exceção (`TypeError`) não muda, e por isso os testes verificam o tipo, e não o texto.

### 4.1 Pontos importantes do código

| Trecho | O que faz |
|---|---|
| `class Animal(ABC)` | Marca `Animal` como classe abstrata (não pode ser instanciada) |
| `@abstractmethod` | Declara um método que toda subclasse concreta **deve** implementar |
| `ir_de_a_para_b()` na classe pai | Chama `self.locomover()`. O `self` é o objeto real (um `Gato`, por exemplo), então a versão do filho é executada. É o padrão *Template Method*, e o próprio polimorfismo em ação |
| `raise AssertionError(...)` dentro do `try` | Garante que o teste **falhe** se a exceção esperada não acontecer |
| `-> str` | Dica de tipo (*type hint*). É só documentação, o Python não valida em tempo de execução |

### 4.2 `pass` × `@abstractmethod` × `raise NotImplementedError`

| Opção na classe pai | Quando a subclasse esquece de implementar | Quando o erro aparece |
|---|---|---|
| `pass` | Retorna `None` sem avisar | Nunca, e o bug fica escondido |
| `raise NotImplementedError` | Lança `NotImplementedError` | Só quando o método é **chamado** |
| `@abstractmethod` + `ABC` | Lança `TypeError` | Já na **criação** do objeto |

---

## 5. Polimorfismo sem herança: duck typing

Em Python, a herança **não é obrigatória** para haver polimorfismo. Na chamada `obj.locomover()`, o Python só verifica se o objeto tem um método com esse nome. Esse comportamento se chama **duck typing**: "se anda como pato e grasna como pato, é um pato".

**Exemplo cotidiano:** uma tomada aceita qualquer aparelho com o plugue certo (geladeira, carregador, ventilador). A tomada não pergunta a "família" do aparelho, apenas se ele encaixa.

Arquivo: [`duck-typing-locomover.py`](duck-typing-locomover.py)

```python
class Drone:  # não herda de Animal
    def locomover(self):
        return "Voando com hélices!"


class Gato:
    def locomover(self):
        return "Andando sobre 4 patas!"


class Pedra:
    pass  # não tem locomover()


def mover_todos(objetos):
    return [obj.locomover() for obj in objetos]


assert mover_todos([Drone(), Gato()]) == ["Voando com hélices!", "Andando sobre 4 patas!"]

try:
    mover_todos([Gato(), Pedra()])
except AttributeError as erro:
    print("Erro esperado:", erro)

print("Duck typing verificado.")
```

**Saída esperada:**

```text
Erro esperado: 'Pedra' object has no attribute 'locomover'
Duck typing verificado.
```

`Drone` e `Gato` não têm classe pai em comum, mas ambos funcionam em `mover_todos`. Já `Pedra` não tem o método, e o erro (`AttributeError`) só aparece **em tempo de execução**. Em Java, esse erro seria barrado na compilação.

| | Herança + ABC | Duck typing |
|---|---|---|
| Exige classe pai | Sim | Não |
| Quando o erro aparece | Na criação do objeto | Na chamada do método |
| Uso típico | Hierarquia real ("é um": gato **é um** animal) | Objetos sem relação que têm a mesma capacidade |

---

## 6. Comparação com Java

```java
abstract class Animal {
    protected String nome;
    Animal(String nome) { this.nome = nome; }
    abstract String locomover();
}

class Gato extends Animal {
    Gato(String nome) { super(nome); }

    @Override
    String locomover() { return "Andando sobre 4 patas!"; }
}

// Uso polimórfico
List<Animal> animais = List.of(new Gato("Mingau"));
for (Animal a : animais) {
    System.out.println(a.locomover());
}
```

| Tema | Python | Java |
|---|---|---|
| Herdar | `class Gato(Animal):` | `class Gato extends Animal` |
| Classe abstrata | `class Animal(ABC)` + `@abstractmethod` | `abstract class` + `abstract` no método |
| Marcar sobrescrita | Não existe obrigação. Desde o Python 3.12 há `@typing.override`, usado apenas por verificadores estáticos | `@Override` (opcional, mas o compilador verifica) |
| Chamar o método do pai | `super().locomover()` | `super.locomover()` |
| Referência ao próprio objeto | `self` explícito como primeiro parâmetro | `this` implícito |
| Polimorfismo sem herança | Duck typing (ou `typing.Protocol`) | Via `interface` (o tipo precisa declarar `implements`) |
| Sobrecarga de método | Não existe (o último `def` vence) | Existe (assinaturas diferentes) |
| Erro de método inexistente | Em tempo de execução (`AttributeError`) | Em tempo de compilação |

---

## 7. Polimorfismo em testes de software

O polimorfismo aparece no dia a dia de QA:

| Situação | Onde está o polimorfismo |
|---|---|
| Rodar a mesma suíte em Chrome, Firefox e Edge (Selenium) | Cada driver implementa `get()`, `find_element()` e `quit()` à sua maneira, e o teste chama sempre os mesmos métodos |
| Fontes de massa de teste (CSV, JSON, banco de dados) | Cada classe tem `carregar()`, e o teste não precisa saber de onde vêm os dados |
| *Mocks* e *fakes* | O objeto falso tem os mesmos métodos do real, e o código testado não percebe a troca (duck typing) |
| Page Object Model | Páginas diferentes podem compartilhar métodos como `abrir()` e `esta_carregada()` herdados de uma `PaginaBase` |

Exemplo com massa de teste:

```python
from abc import ABC, abstractmethod


class FonteDeDados(ABC):
    @abstractmethod
    def carregar(self) -> list[dict]: ...


class FonteFixa(FonteDeDados):
    def carregar(self):
        return [{"usuario": "ana", "senha_valida": True}]


class FonteVazia(FonteDeDados):
    def carregar(self):
        return []


def contar_casos(fonte: FonteDeDados) -> int:
    return len(fonte.carregar())


assert contar_casos(FonteFixa()) == 1
assert contar_casos(FonteVazia()) == 0
```

Em `assert` sem erro, nada é impresso.

**Regra para testar hierarquias:** escreva um teste para **cada subclasse** e um teste do **contrato** (que a classe pai abstrata não instancia e que subclasses incompletas falham). Assim, um `Cavalo` adicionado no futuro sem `locomover()` é barrado pelos testes.

---

## 8. Tabela-resumo

| Conceito | Definição curta | Em Python |
|---|---|---|
| Herança | Subclasse reaproveita e especializa a classe pai | `class Gato(Animal):` |
| Sobrescrita | Subclasse redefine um método da classe pai | `def locomover(self):` na subclasse |
| Polimorfismo | Mesma chamada, comportamentos diferentes conforme o tipo do objeto | `for a in animais: a.locomover()` |
| Classe abstrata | Define um contrato e não pode ser instanciada | `class Animal(ABC)` + `@abstractmethod` |
| Duck typing | Polimorfismo sem herança, basta ter o método | Qualquer objeto com `locomover()` |
| `super()` | Acessa a versão do método na classe pai | `super().__init__(nome, especie)` |
| Teste de polimorfismo | Verificar o retorno de cada subclasse e o contrato | `assert gato.locomover() == "..."` |