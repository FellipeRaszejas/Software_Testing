# Iteradores em Python

Este guia explica o protocolo de iteração do Python: o que é um iterador, como o `for` funciona por baixo, a diferença entre **iterável** e **iterador** e como criar os dois. Também mostra como um iterador economiza memória ao gerar massa de teste sob demanda.

## Sumário

1. [O problema: sequências grandes](#1-o-problema-sequências-grandes)
2. [Iterável × iterador](#2-iterável--iterador)
3. [O que o for faz por baixo](#3-o-que-o-for-faz-por-baixo)
4. [Criando um iterador: lista de nomes](#4-criando-um-iterador-lista-de-nomes)
5. [Iterável reutilizável](#5-iterável-reutilizável)
6. [Economia de memória: massa de teste sob demanda](#6-economia-de-memória-massa-de-teste-sob-demanda)
7. [Correção das anotações da aula](#7-correção-das-anotações-da-aula)
8. [Comparação com Java](#8-comparação-com-java)
9. [Tabela-resumo](#9-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Cada arquivo lista o significado dos seus marcadores no cabeçalho.

---

## 1. O problema: sequências grandes

Uma lista guarda **todos** os valores na memória ao mesmo tempo. Com 10 itens isso não importa, mas com 10 milhões de registros (linhas de um log, usuários de teste, resultados de consulta) a memória pode acabar.

A alternativa é produzir **um valor por vez, só quando ele for pedido**. Isso se chama **avaliação preguiçosa** (*lazy evaluation*), e o mecanismo do Python para ela é o **iterador**.

**Exemplo cotidiano:** a fila de senhas de um banco. O painel não imprime as 500 senhas do dia de uma vez. Ele mostra a **próxima** quando o caixa chama, e só guarda "qual foi a última". Quando acabam as senhas, o painel avisa que não há mais ninguém.

| Painel de senhas | Iterador |
|---|---|
| Botão "chamar próximo" | `next()` → `__next__` |
| "Última senha chamada" | Estado interno (posição) |
| "Não há mais senhas" | `StopIteration` |
| Não imprime todas as senhas antes | Não cria todos os valores antes |

Medição real (Python 3.13):

| Objeto | Memória |
|---|---|
| `list(range(1_000_000))` | 8.000.056 bytes |
| `range(1_000_000)` | 48 bytes |
| `iter(range(1_000_000))` | 40 bytes |

> **Importante:** o ganho de memória só existe quando os valores são **gerados** sob demanda (como `range` ou a leitura de um arquivo linha a linha). Um iterador que percorre uma tupla já pronta, como o da seção 4, **não** economiza memória, porque a tupla já está toda na memória. Ali o objetivo é entender o protocolo.

---

## 2. Iterável × iterador

Essa é a distinção central do tema, e as anotações da aula misturam os dois:

| | **Iterável** (*iterable*) | **Iterador** (*iterator*) |
|---|---|---|
| O que é | Algo que **pode ser percorrido** | O objeto que **faz** o percurso, um valor por vez |
| Método obrigatório | `__iter__` (devolve um iterador) | `__iter__` (devolve **a si mesmo**) **e** `__next__` |
| Guarda posição? | Não | Sim |
| Pode ser percorrido de novo? | Sim, cada `for` pede um iterador novo | **Não**: depois de esgotado, fica vazio |
| Exemplos nativos | `list`, `tuple`, `str`, `dict`, `set`, `range` | `iter([1, 2])`, um arquivo aberto, `zip(...)`, `map(...)` |

**Exemplo cotidiano:** o **livro** é o iterável, e o **marcador de página** é o iterador. Várias pessoas podem ler o mesmo livro, cada uma com o seu marcador. O marcador sabe onde parou, mas não tem como voltar para o começo sozinho.

Todo iterador também é iterável, porque tem `__iter__`. O contrário não vale: uma lista é iterável, mas não é um iterador (não tem `__next__`).

---

## 3. O que o for faz por baixo

O laço

```python
for nome in colecao:
    print(nome)
```

é executado pelo Python mais ou menos assim:

```python
iterador = iter(colecao)        # 1. chama colecao.__iter__() uma vez
while True:
    try:
        nome = next(iterador)   # 2. chama iterador.__next__() a cada volta
    except StopIteration:       # 3. StopIteration = fim, o for sai sem erro
        break
    print(nome)
```

| Passo | Função nativa | Método chamado | Quantas vezes |
|---|---|---|---|
| Obter o iterador | `iter(x)` | `x.__iter__()` | 1 |
| Pegar o próximo valor | `next(it)` | `it.__next__()` | Uma por valor, mais uma no final |
| Encerrar | — | `__next__` lança `StopIteration` | 1 |

`StopIteration` é uma exceção, mas aqui ela **não é erro**: é o sinal combinado de "acabou". O `for`, `list()`, `sum()`, `in` e outras construções a capturam sozinhos.

---

## 4. Criando um iterador: lista de nomes

**Ideia:** percorrer a tupla `nomes`, entregando um nome por vez já formatado com inicial maiúscula.

Arquivo: [`iterador-nomes.py`](iterador-nomes.py)

```python
# Iterador próprio: percorre uma sequência de nomes, um valor por vez.
# Marcadores de tema nos comentários:
#   [1] protocolo de iterador: __iter__ e __next__
#   [2] StopIteration: o sinal de "acabou"
#   [3] o que o for faz por baixo (iter + next)
#   [4] iterador se esgota: só pode ser percorrido uma vez


class MeuIterador:
    def __init__(self, nomes):
        self.nomes = nomes  # sequência a percorrer
        self.posicao = 0  # estado: onde o iterador está

    # [1] __iter__ devolve o próprio iterador (é o que o for pede primeiro)
    def __iter__(self):
        return self

    # [1] __next__ entrega o PRÓXIMO valor e avança a posição
    def __next__(self):
        # [2] Sem mais valores: lança StopIteration (o for entende e para, sem erro)
        if self.posicao >= len(self.nomes):
            raise StopIteration
        nome = self.nomes[self.posicao]
        self.posicao += 1
        return nome.title()  # transforma o valor na entrega: "fellipe" -> "Fellipe"


nomes = ("fellipe", "julio", "carlos", "samuel")

# ---------------------------- Uso ----------------------------

# O for recebe uma INSTÂNCIA: MeuIterador(nomes), e não a classe MeuIterador
for nome in MeuIterador(nomes):
    print(nome)

# --------------------------- Testes --------------------------

# [1] list() também consome o iterador inteiro
assert list(MeuIterador(nomes)) == ["Fellipe", "Julio", "Carlos", "Samuel"]

# [3] O for por baixo: iter() uma vez, depois next() até StopIteration
iterador = iter(MeuIterador(nomes))  # chama __iter__
assert next(iterador) == "Fellipe"  # chama __next__
assert next(iterador) == "Julio"
assert next(iterador) == "Carlos"
assert next(iterador) == "Samuel"

# [2] Depois do último valor, next() lança StopIteration
try:
    next(iterador)
    raise AssertionError("deveria ter lançado StopIteration")
except StopIteration:
    pass

# [3] next() com valor padrão: em vez de lançar, devolve o padrão
assert next(iterador, "fim") == "fim"

# [4] Iterador esgotado: a segunda passada não entrega nada
iterador_unico = MeuIterador(nomes)
assert len(list(iterador_unico)) == 4
assert list(iterador_unico) == []  # vazio: a posição ficou no fim

# Sequência vazia: o for simplesmente não executa nenhuma vez
assert list(MeuIterador(())) == []

# [1] Erro comum: passar a CLASSE para o for, em vez de uma instância
try:
    for _ in MeuIterador:
        pass
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Fellipe
Julio
Carlos
Samuel
Todos os asserts passaram.
```

### 4.1 Explicação

| Trecho | Marcador | O que faz |
|---|---|---|
| `self.posicao = 0` | [1] | Estado do iterador: o índice do próximo valor |
| `__iter__` → `return self` | [1] | O objeto já é o iterador, então devolve a si mesmo |
| `if self.posicao >= len(self.nomes): raise StopIteration` | [2] | Checa o fim **antes** de acessar o índice, evitando `IndexError` |
| `self.posicao += 1` | [1] | Avança para a próxima chamada |
| `next(iterador, "fim")` | [3] | Com o segundo argumento, `next()` devolve o padrão em vez de lançar `StopIteration` |
| `list(iterador_unico) == []` | [4] | O iterador esgotou e não volta ao início |

### 4.2 Duas formas de detectar o fim

| Forma | Código | Observação |
|---|---|---|
| Checar antes (este guia) | `if self.posicao >= len(...): raise StopIteration` | Explícita. Exige uma sequência com tamanho conhecido |
| Capturar o erro (aula da DIO) | `try: valor = self.numeros[self.contador]` … `except IndexError: raise StopIteration` | Estilo EAFP (*Easier to Ask Forgiveness than Permission*, "tentar e tratar o erro"), comum em Python |

As duas funcionam. O exemplo da DIO (`MeuIterador`, que devolve cada número multiplicado por 2) usa a segunda forma.

---

## 5. Iterável reutilizável

O iterador da seção 4 se esgota. Para uma coleção que possa ser percorrida **várias vezes**, separam-se os papéis: a classe **iterável** guarda os dados e, a cada `for`, cria um **iterador novo**.

Arquivo: [`iteravel-reutilizavel.py`](iteravel-reutilizavel.py)

```python
# Iterável x iterador: como permitir percorrer a mesma coleção várias vezes.
# Marcadores de tema nos comentários:
#   [1] iterável: tem __iter__ que devolve um iterador NOVO a cada chamada
#   [2] iterador: guarda a posição e tem __next__
#   [3] tipos nativos seguem a mesma regra (list é iterável, iter(list) é iterador)


# [2] Iterador: sabe onde parou
class IteradorTurma:
    def __init__(self, alunos):
        self._alunos = alunos
        self._posicao = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._posicao >= len(self._alunos):
            raise StopIteration
        aluno = self._alunos[self._posicao]
        self._posicao += 1
        return aluno


# [1] Iterável: guarda os dados e fabrica um iterador novo a cada for
class Turma:
    def __init__(self, *alunos):
        self._alunos = alunos  # tupla com os nomes

    def __iter__(self):
        return IteradorTurma(self._alunos)  # sempre começa da posição 0


# ---------------------------- Uso ----------------------------

turma = Turma("Fellipe", "Julio", "Carlos", "Samuel")
print("Chamada 1:", ", ".join(turma))
print("Chamada 2:", ", ".join(turma))

# --------------------------- Testes --------------------------

# [1] O iterável pode ser percorrido quantas vezes quiser
assert list(turma) == list(turma) == ["Fellipe", "Julio", "Carlos", "Samuel"]

# [1] Cada iter() cria um iterador independente
it_a, it_b = iter(turma), iter(turma)
assert it_a is not it_b
assert next(it_a) == "Fellipe"
assert next(it_a) == "Julio"
assert next(it_b) == "Fellipe"  # it_b não foi afetado por it_a

# [1] Laços aninhados funcionam (cada for pede seu próprio iterador)
pares = [(a, b) for a in turma for b in turma if a < b]
assert len(pares) == 6  # combinações de 4 alunos, 2 a 2

# [1] O iterável NÃO tem __next__; o iterador tem
assert not hasattr(turma, "__next__")
assert hasattr(iter(turma), "__next__")

# [3] Tipos nativos: list é iterável; iter(list) é iterador
lista = [10, 20]
assert not hasattr(lista, "__next__")
it_lista = iter(lista)
assert iter(it_lista) is it_lista  # iterador devolve a si mesmo
assert list(it_lista) == [10, 20]
assert list(it_lista) == []  # esgotou
assert list(lista) == [10, 20]  # a lista continua inteira

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Chamada 1: Fellipe, Julio, Carlos, Samuel
Chamada 2: Fellipe, Julio, Carlos, Samuel
Todos os asserts passaram.
```

| Classe | Papel | `__iter__` devolve | Tem `__next__` |
|---|---|---|---|
| `Turma` | Iterável (o livro) | Um `IteradorTurma` **novo** | Não |
| `IteradorTurma` | Iterador (o marcador) | `self` | Sim |

**Por que isso importa em testes:** um iterador consumido numa verificação fica vazio para a próxima. Um teste que faz `assert len(list(resultado)) == 4` e depois `assert "Julio" in resultado` falha no segundo assert se `resultado` for um iterador, e não por um defeito do sistema. Quando o dado precisa ser verificado mais de uma vez, converta uma vez: `itens = list(resultado)`.

---

## 6. Economia de memória: massa de teste sob demanda

Aqui o iterador **gera** cada usuário de teste na hora do `next()`. Nenhum usuário existe antes de ser pedido.

Arquivo: [`iterador-massa-de-teste.py`](iterador-massa-de-teste.py)

```python
# Iterador que GERA massa de teste sob demanda, sem guardar tudo na memória.
# Marcadores de tema nos comentários:
#   [1] avaliação preguiçosa (lazy): o valor é criado só quando pedido
#   [2] comparação de memória: lista pronta x iterador
#   [3] iterador infinito: limite definido por quem consome
import itertools
import sys


class UsuariosDeTeste:
    """Gera usuários fictícios: {"login": "usuario_0001", "idade": 18..80}."""

    def __init__(self, quantidade=None):
        self.quantidade = quantidade  # None = infinito  [3]
        self.gerados = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.quantidade is not None and self.gerados >= self.quantidade:
            raise StopIteration
        self.gerados += 1
        # [1] O dicionário só passa a existir agora, na hora do next()
        return {
            "login": f"usuario_{self.gerados:04d}",
            "idade": 18 + (self.gerados * 7) % 63,  # varia de forma previsível entre 18 e 80
        }


# ---------------------------- Uso ----------------------------

for usuario in UsuariosDeTeste(3):
    print(usuario)

# --------------------------- Testes --------------------------

# Conteúdo previsível: massa de teste reproduzível
assert list(UsuariosDeTeste(2)) == [
    {"login": "usuario_0001", "idade": 25},
    {"login": "usuario_0002", "idade": 32},
]

# [1] Nada é gerado antes de pedir
gerador = UsuariosDeTeste(1_000_000)
assert gerador.gerados == 0
next(gerador)
assert gerador.gerados == 1  # só 1 de 1 milhão foi criado

# [1] Toda idade fica entre os limites esperados
assert all(18 <= u["idade"] <= 80 for u in UsuariosDeTeste(500))

# [2] Memória: o objeto iterador tem tamanho fixo; a lista cresce com os itens
lista_pronta = list(UsuariosDeTeste(10_000))
tamanho_lista = sys.getsizeof(lista_pronta)  # só a lista, sem contar os dicionários
tamanho_iterador = sys.getsizeof(UsuariosDeTeste(10_000))
print(f"Lista com 10 mil usuários: {tamanho_lista:,} bytes (fora os dicionários)")
print(f"Iterador para 10 mil usuários: {tamanho_iterador} bytes")
assert tamanho_iterador < tamanho_lista

# [3] Iterador infinito: islice pega só os N primeiros
primeiros_5 = list(itertools.islice(UsuariosDeTeste(), 5))
assert [u["login"] for u in primeiros_5][-1] == "usuario_0005"

print("Todos os asserts passaram.")
```

**Saída esperada** (Python 3.13, 64 bits):

```text
{'login': 'usuario_0001', 'idade': 25}
{'login': 'usuario_0002', 'idade': 32}
{'login': 'usuario_0003', 'idade': 39}
Lista com 10 mil usuários: 85,176 bytes (fora os dicionários)
Iterador para 10 mil usuários: 48 bytes
Todos os asserts passaram.
```

> Os valores em bytes podem variar entre versões e sistemas. O que importa é a proporção: a lista cresce com a quantidade de itens, e o iterador não.

| Ponto | Explicação |
|---|---|
| `f"{self.gerados:04d}"` | Formata o número com 4 dígitos e zeros à esquerda: `1` → `0001` |
| `18 + (n * 7) % 63` | Idade **previsível** entre 18 e 80. Massa de teste reproduzível evita resultados diferentes a cada execução |
| `quantidade=None` | Iterador **infinito**: nunca lança `StopIteration` sozinho |
| `itertools.islice(it, 5)` | Pega só os 5 primeiros de um iterador, inclusive infinito. `list()` direto num infinito nunca terminaria |
| `sys.getsizeof` | Tamanho do objeto em si. Na lista, não inclui os dicionários dentro dela, então o gasto real é ainda maior |

**Uso real em QA:** ler um arquivo de log de vários GB linha a linha (`for linha in open("app.log")`, já que o arquivo aberto é um iterador), percorrer resultados paginados de uma API ou alimentar um teste de carga com milhões de registros.

---

## 7. Correção das anotações da aula

### 7.1 Texto

| Anotação original | Situação | Correção |
|---|---|---|
| "objetos que é uma sequência de valor pode ter problemas quando for muito grande" | ✅ Ideia certa | Sequências **guardadas inteiras na memória** (listas, tuplas) ocupam memória proporcional ao tamanho |
| "o Python permite otimizá-los" | ⚠️ Vago | O Python permite **produzir os valores sob demanda** (avaliação preguiçosa), um por vez, em vez de guardar todos |
| "Interadores", "interáveis" | Ortografia | **Iteradores**, **iteráveis** (de *iterar*, "repetir", e não de "interagir") |
| "contém um número contável de valores" | ⚠️ Impreciso | O iterador **não contém** os valores, ele **entrega** um por vez. E não precisa ser finito: pode ser infinito (seção 6, `UsuariosDeTeste()`) |
| "exemplo: lista de nomes" | ⚠️ Mistura os conceitos | A lista é um **iterável**, e não um iterador. `iter(lista_de_nomes)` é que devolve um iterador |
| "dois métodos obrigatórios: `__iter__` e `__next__`" | ✅ Correto para **iterador** | Para **iterável** basta `__iter__` |

### 7.2 Esboço de código

| # | Trecho | Problema | Correção |
|---|---|---|---|
| 1 | `class meuIterador` | Faltam os dois-pontos (`SyntaxError`). Nome fora da convenção | `class MeuIterador:`, com classes em *PascalCase* (cada palavra começa com maiúscula, conforme a PEP 8) |
| 2 | `pass` logo após a classe e `nomes = (...)` entre a classe e os métodos | Os métodos ficaram fora da classe (indentação) | Métodos indentados dentro da classe. Os dados entram pelo `__init__` |
| 3 | `def __iter__(self)` com `pass` | Faltam os dois-pontos. Com `pass`, devolve `None` e o `for` lança `TypeError: iter() returned non-iterator of type 'NoneType'` (testado) | `return self` |
| 4 | `__next__` só com `raise StopIteration` | O iterador termina na primeira chamada e nunca entrega nenhum valor | Entregar o próximo valor e lançar `StopIteration` só quando acabar |
| 5 | Sem `__init__` | Não há onde guardar os nomes nem a posição atual | `__init__(self, nomes)` com `self.posicao = 0` |
| 6 | `for i in meuIterador` | Percorre a **classe**, e não um objeto: `TypeError: 'type' object is not iterable` (testado) | `for nome in MeuIterador(nomes):` |
| 7 | `print(i)` sem indentação | `IndentationError`: o corpo do `for` precisa estar indentado | Indentar com 4 espaços |

---

## 8. Comparação com Java

```java
class MeuIterador implements Iterator<String> {
    private final String[] nomes;
    private int posicao = 0;

    MeuIterador(String[] nomes) { this.nomes = nomes; }

    @Override public boolean hasNext() { return posicao < nomes.length; }
    @Override public String next() {
        if (!hasNext()) throw new NoSuchElementException();
        return nomes[posicao++];
    }
}
```

| Tema | Python | Java |
|---|---|---|
| Iterável | `__iter__` | `interface Iterable<T>` → `iterator()` |
| Iterador | `__iter__` + `__next__` | `interface Iterator<T>` → `hasNext()` + `next()` |
| Saber se há próximo | Não existe: tenta `next()` e o fim é sinalizado por `StopIteration` | `hasNext()` pergunta antes |
| Fim da sequência | `raise StopIteration` | `hasNext()` retorna `false`. `next()` além do fim lança `NoSuchElementException` |
| Laço | `for x in iteravel:` | `for (String x : iteravel)` (for-each) |
| Sequência preguiçosa nativa | `range`, arquivos, `map`, `zip`, geradores | `Stream<T>` (`Stream.iterate`, `IntStream.range`) |
| Pegar só os N primeiros | `itertools.islice(it, n)` | `stream.limit(n)` |

---

## 9. Tabela-resumo

| Conceito | Definição curta | Em Python |
|---|---|---|
| Iterável | Pode ser percorrido. Cada `for` pede um iterador novo | Tem `__iter__` (`list`, `tuple`, `str`, `Turma`) |
| Iterador | Entrega um valor por vez e guarda a posição | `__iter__` (devolve `self`) + `__next__` |
| `iter(x)` | Obtém um iterador de `x` | Chama `x.__iter__()` |
| `next(it)` | Pega o próximo valor | Chama `it.__next__()` |
| `StopIteration` | Sinal de fim (não é erro para o `for`) | `raise StopIteration` no `__next__` |
| Esgotamento | Iterador percorrido não volta ao início | Segunda passada vem vazia |
| Avaliação preguiçosa | Valor criado só quando pedido | Economiza memória quando os valores são gerados |
| Iterador infinito | Nunca lança `StopIteration` | Consumir com `itertools.islice` ou `break` |

---

## Fontes

- Glossário oficial do Python, verbetes *iterable* e *iterator* (português): <https://docs.python.org/pt-br/3/glossary.html#term-iterator>
- Documentação de tipos iteradores (português): <https://docs.python.org/pt-br/3/library/stdtypes.html#iterator-types>
- Documentação de `itertools.islice` (português): <https://docs.python.org/pt-br/3/library/itertools.html#itertools.islice>
- Repositório de aulas da DIO, módulo "03 - Decoradores, Iteradores e Geradores", aula 6: <https://github.com/digitalinnovationone/trilha-python-dio>