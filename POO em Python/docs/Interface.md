# Métodos de Instância, de Classe e Estáticos em Python

Este guia mostra os três tipos de método de uma classe Python: de instância (`self`), de classe (`@classmethod`, `cls`) e estático (`@staticmethod`). Para cada um, explica o que o método recebe, quando usar e como testar. Antes, revisa a diferença entre classe e objeto, que é a base dessa distinção.

## Sumário

1. [Revisão: classe × objeto (instância)](#1-revisão-classe--objeto-instância)
2. [Os três tipos de método](#2-os-três-tipos-de-método)
3. [Código original e erros encontrados](#3-código-original-e-erros-encontrados)
4. [Código corrigido](#4-código-corrigido)
5. [Versão testável com assert](#5-versão-testável-com-assert)
6. [Correção das anotações da aula](#6-correção-das-anotações-da-aula)
7. [Comparação com Java](#7-comparação-com-java)
8. [Tabela-resumo](#8-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Neste guia: `[1]` construtor e instância, `[2]` método de classe, `[3]` método estático.

---

## 1. Revisão: classe × objeto (instância)

**Classe** é o molde: define quais atributos e métodos os objetos terão. **Objeto** (ou **instância**, que é sinônimo) é cada exemplar concreto criado a partir da classe, com seus próprios dados na memória.

**Exemplo cotidiano:** a fôrma de biscoito em formato de estrela é a classe. Cada biscoito assado com ela é um objeto, e cada um pode receber uma cobertura de cor diferente (atributos de instância).

<p align="center">
  <img src="imagens/classe-objeto-instancia-molde.jpg" alt="Infográfico com uma fôrma de estrela representando a classe, um biscoito assado representando o objeto e três biscoitos coloridos representando instâncias da classe Computador" width="80%">
</p>

*Ilustração gerada por IA: classe como fôrma e objetos como biscoitos. Ver as ressalvas abaixo.*

**Ressalvas sobre a ilustração:**

| O que a imagem mostra | Situação | Explicação |
|---|---|---|
| "Objeto" e "Instâncias" como etapas diferentes | ⚠️ Impreciso | São sinônimos. `Computador(...)` já cria uma instância, e não existe um "objeto" intermediário que depois vira "instâncias" |
| "Cópias independentes na memória" | ⚠️ Impreciso | Instâncias não são cópias de um objeto. Cada chamada `Computador(...)` cria um objeto novo a partir da classe. Atributos de classe nem são copiados (ver o guia [Atributos de Classe e de Instância](../atributos-classe-instancia-python/atributos-classe-instancia.md)) |
| "new / `__init__`" | ⚠️ Mistura de linguagens | `new` é a palavra-chave do Java. Em Python, a criação passa por `__new__` (aloca o objeto) e depois por `__init__` (inicializa os atributos), ambos chamados automaticamente por `Computador(...)` |
| Biscoitos rotulados `computador_01` (Preto, R$ 5000) | ⚠️ Metáfora misturada | A analogia do biscoito ganha rótulos de computador. O conceito continua válido, cada instância com seus próprios dados |

### 1.1 Relação com os tipos de método

| Recebe automaticamente | Enxerga | Tipo de método |
|---|---|---|
| `self` (o biscoito) | Dados daquele objeto e da classe | Método de instância |
| `cls` (a fôrma) | Dados da classe, sem nenhum objeto específico | Método de classe |
| Nada | Só os parâmetros que recebe | Método estático |

---

## 2. Os três tipos de método

| Tipo | Decorador | 1º parâmetro automático | Chamada típica | Uso principal |
|---|---|---|---|---|
| De instância | — | `self` (o objeto) | `p.falar()` | Ler e alterar dados do objeto |
| De classe | `@classmethod` | `cls` (a classe) | `Pessoa.criar_a_partir_data_nascimento(...)` | Métodos de fábrica (*factory methods*) e estado da classe |
| Estático | `@staticmethod` | Nenhum | `Pessoa.e_maior_idade(20)` | Funções utilitárias ligadas ao tema da classe |

**Decorador:** a linha `@nome` logo acima de um `def` modifica o comportamento da função. Aqui, `@classmethod` faz o Python passar a classe como primeiro argumento, e `@staticmethod` faz o Python não passar nada automaticamente.

**Método de fábrica (*factory method*):** método que cria e retorna um objeto a partir de dados em outro formato. Exemplo: criar uma `Pessoa` a partir da data de nascimento, em vez de receber a idade pronta.

**Exemplo cotidiano:** numa padaria, "decorar este biscoito" age sobre um biscoito específico (instância). "Produzir um biscoito a partir de um pedido por telefone" usa a fôrma para gerar um biscoito novo (classe, fábrica). "Converter gramas em xícaras" é útil na cozinha, mas não depende nem do biscoito nem da fôrma (estático).

---

## 3. Código original e erros encontrados

```python
class Pessoa:
    #Metodo construtor
    def __init__(self, nome, idade):
        #atributos para construção de pessoa
        self.nome = self.nome
        self.idade
        
        #metodo de classe
        @classmethod
        #print(cls)
        def cirar_apartir_data_nascimento(self, ano, mes, dia, nome):
            idade = 2026- ano
            return Pessoa(nome, idade)
        
        @staticmethod
        def e_maior_idade(idade):
            return idade >= 18
        #Criando pessoa
    
        p = Pessoa("Raszejas", 21)
        #trazendo as informações de pessoa
        print(p.nome, p.idade)
```

**Resultado ao executar:** o arquivo roda **sem erro e sem nenhuma saída**. Toda a lógica ficou indentada dentro do `__init__`, e o `__init__` só executa quando um objeto é criado. Como nenhum código fora da classe cria um objeto, nada acontece. Esse falso positivo é perigoso: "rodou sem erro" não significa "funciona".

Ao criar um objeto de fora da classe (`Pessoa("Raszejas", 21)`), o erro aparece:

```text
AttributeError: 'Pessoa' object has no attribute 'nome'
```

| # | Trecho | Problema | Correção |
|---|---|---|---|
| 1 | Indentação de `@classmethod`, `@staticmethod` e `p = Pessoa(...)` | Ficaram **dentro** do `__init__`, viraram funções locais e nunca pertenceram à classe | Métodos no mesmo nível do `__init__`. Criação do objeto fora da classe, sem indentação |
| 2 | `self.nome = self.nome` | Lê `self.nome` antes de ele existir e lança `AttributeError` | `self.nome = nome` (o valor vem do parâmetro) |
| 3 | `self.idade` | Só lê o atributo, sem atribuir. Também lançaria `AttributeError` | `self.idade = idade` |
| 4 | `p = Pessoa(...)` dentro do `__init__` | Mesmo corrigindo os itens 2 e 3, cada `Pessoa` criaria outra `Pessoa` sem fim e lançaria `RecursionError` (testado) | Criar objetos fora da classe |
| 5 | `def cirar_apartir...(self, ...)` | Erro de digitação, e o 1º parâmetro de um `@classmethod` recebe a **classe**, que por convenção se chama `cls` | `criar_a_partir_data_nascimento(cls, ...)` |
| 6 | `return Pessoa(nome, idade)` | Fixa a classe: uma subclasse `Aluno` que chamar o método receberia uma `Pessoa` | `return cls(nome, idade)` |
| 7 | `idade = 2026 - ano` | Ano fixo no código e ignora `mes` e `dia`: quem nasceu em 14/12/2005 teria 21 em 13/12/2026, mas tem 20 | Calcular com `datetime.date` e descontar 1 se o aniversário ainda não chegou |
| 8 | `#print(cls)` entre o decorador e o `def` | Não é erro: comentários são ignorados ali (testado). Mas atrapalha a leitura | Mover para dentro do método, se for útil para depuração |

---

## 4. Código corrigido

Arquivo: [`pessoa-metodos.py`](pessoa-metodos.py)

```python
from datetime import date


class Pessoa:
    # [1] Método construtor: inicializa o objeto recém-criado
    def __init__(self, nome, idade):
        # [1] Atributos de instância: cada Pessoa guarda os seus
        self.nome = nome
        self.idade = idade

    # [2] Método de classe: fica no corpo da CLASSE, mesmo nível do __init__
    @classmethod
    def criar_a_partir_data_nascimento(cls, ano, mes, dia, nome):
        # [3] Reaproveita o método estático para calcular a idade
        idade = cls.calcular_idade(date(ano, mes, dia))
        # [2] cls(...) em vez de Pessoa(...): funciona também para subclasses
        return cls(nome, idade)

    # [3] Método estático: só usa os parâmetros que recebe
    @staticmethod
    def calcular_idade(nascimento, hoje=None):
        hoje = hoje or date.today()
        ainda_nao_fez = (hoje.month, hoje.day) < (nascimento.month, nascimento.day)
        return hoje.year - nascimento.year - ainda_nao_fez

    # [3] Método estático: regra de negócio que não depende de objeto nem de classe
    @staticmethod
    def e_maior_idade(idade):
        return idade >= 18

    # [1] Texto exibido por print(objeto)
    def __str__(self):
        return f"{self.nome}, {self.idade} anos"


# [1] Criando pessoa: FORA da classe, sem indentação
p = Pessoa("Raszejas", 21)
print(p.nome, p.idade)

# [2] Criando pessoa pelo método de fábrica (chamado pela classe, sem objeto)
p2 = Pessoa.criar_a_partir_data_nascimento(2005, 3, 10, "Ana")
print(p2)

# [3] Método estático chamado pela classe
print(Pessoa.e_maior_idade(p.idade))
```

**Saída esperada** (executado em 13/12/2026):

```text
Raszejas 21
Ana, 21 anos
True
```

> A idade de "Ana" depende da data em que o arquivo roda, porque `date.today()` muda. Por isso a versão testável (seção 5) recebe a data de hoje como parâmetro.

### 4.1 Explicação

| Trecho | Marcador | O que faz |
|---|---|---|
| `self.nome = nome` | [1] | Guarda o parâmetro no objeto |
| `@classmethod` + `cls` | [2] | O Python passa a classe (`Pessoa` ou a subclasse que chamou) como `cls` |
| `cls.calcular_idade(...)` | [2] e [3] | O método de classe usa o estático: os dois tipos podem trabalhar juntos |
| `(hoje.month, hoje.day) < (nascimento.month, nascimento.day)` | [3] | Compara tuplas elemento a elemento: primeiro o mês e, se empatar, o dia. O resultado `True`/`False` vale `1`/`0` na subtração |
| `hoje=None` | [3] | Parâmetro opcional. Sem ele, usa a data atual. Nos testes, recebe uma data fixa |

---

## 5. Versão testável com assert

Esta versão acrescenta um atributo de classe `total_criadas`, para mostrar o método de classe **modificando o estado da classe**, e uma subclasse `Aluno`, para provar a vantagem de `cls`.

Arquivo: [`pessoa-metodos-testavel.py`](pessoa-metodos-testavel.py)

```python
from datetime import date


class Pessoa:
    total_criadas = 0  # [2] atributo de classe, alterado pelo método de classe

    def __init__(self, nome, idade):  # [1]
        self.nome = nome
        self.idade = idade
        Pessoa.registrar_criacao()  # [2]

    @classmethod
    def registrar_criacao(cls):  # [2] acessa e MODIFICA o estado da classe
        cls.total_criadas += 1

    @classmethod
    def criar_a_partir_data_nascimento(cls, ano, mes, dia, nome, hoje=None):  # [2]
        idade = cls.calcular_idade(date(ano, mes, dia), hoje)
        return cls(nome, idade)

    @staticmethod
    def calcular_idade(nascimento, hoje=None):  # [3]
        hoje = hoje or date.today()
        ainda_nao_fez = (hoje.month, hoje.day) < (nascimento.month, nascimento.day)
        return hoje.year - nascimento.year - ainda_nao_fez

    @staticmethod
    def e_maior_idade(idade):  # [3]
        return idade >= 18


class Aluno(Pessoa):  # subclasse, para provar a vantagem de cls
    pass


HOJE = date(2026, 12, 13)

# [3] Valores-limite da idade: véspera, dia e dia seguinte do aniversário
assert Pessoa.calcular_idade(date(2005, 12, 14), HOJE) == 20
assert Pessoa.calcular_idade(date(2005, 12, 13), HOJE) == 21
assert Pessoa.calcular_idade(date(2005, 12, 12), HOJE) == 21

# [3] Valores-limite da maioridade
assert Pessoa.e_maior_idade(17) is False
assert Pessoa.e_maior_idade(18) is True
assert Pessoa.e_maior_idade(19) is True

# [3] Método estático também pode ser chamado pelo objeto (mas não recebe o objeto)
p = Pessoa("Raszejas", 21)
assert p.e_maior_idade(p.idade) is True

# [2] Método de fábrica retorna um objeto pronto
ana = Pessoa.criar_a_partir_data_nascimento(2005, 3, 10, "Ana", HOJE)
assert (ana.nome, ana.idade) == ("Ana", 21)

# [2] Chamado pela subclasse, cls é Aluno -> cria um Aluno, não uma Pessoa
bia = Aluno.criar_a_partir_data_nascimento(2010, 1, 1, "Bia", HOJE)
assert type(bia) is Aluno
assert isinstance(bia, Pessoa)

# [2] Método de classe modificou o atributo de classe a cada criação
assert Pessoa.total_criadas == 3  # p, ana, bia

# [1] Atributos de instância separados por objeto
assert vars(p) == {"nome": "Raszejas", "idade": 21}

print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Todos os asserts passaram.
```

### 5.1 Técnicas de teste aplicadas

| Técnica | Onde aparece | Por quê |
|---|---|---|
| Análise de valor-limite (*boundary value analysis*) | 17/18/19 anos e véspera/dia/dia seguinte do aniversário | Erros costumam aparecer nas fronteiras (`>` no lugar de `>=`, esquecer o mês) |
| Data injetada (`hoje=HOJE`) | `calcular_idade` e `criar_a_partir_data_nascimento` | Sem isso, o teste muda de resultado conforme o dia em que roda (*flaky test*) |
| Teste de tipo com subclasse | `type(bia) is Aluno` | Detecta o erro de usar `Pessoa(...)` no lugar de `cls(...)` |

---

## 6. Correção das anotações da aula

Anotações originais:

> "metodo da classe: Estão ligados diretamente a clase, tendo acesso ao estado da classe por receberem um parâmetro que aponta para a classe e pode modificar ou acesso e são usados para criar metodos de fabrica"
>
> "metodo estatico não recebe argumentos a classe em si, ele criar funções utilitarias"

| Trecho | Situação | Ajuste |
|---|---|---|
| "metodo", "clase", "estatico", "utilitarias" | Ortografia | método, classe, estático, utilitárias |
| "ligados diretamente à classe ... parâmetro que aponta para a classe" | ✅ Correto | Esse parâmetro é o `cls` |
| "pode modificar ou acesso" | Frase incompleta | "pode acessar e modificar o estado da **classe** (atributos de classe), mas não o de um objeto específico, pois não recebe `self`" |
| "usados para criar métodos de fábrica" | ⚠️ Impreciso | O método de classe **é** o método de fábrica. Ele não cria outros métodos, ele **cria objetos** |
| "não recebe argumentos a classe em si" | ⚠️ Ambíguo | O estático pode receber argumentos normais (`e_maior_idade(idade)`). O que ele não recebe é o argumento **automático**: nem `self`, nem `cls` |
| "ele criar funções utilitárias" | ⚠️ Impreciso | Ele **é** uma função utilitária agrupada dentro da classe por pertencer ao mesmo tema |

Versão corrigida:

> **Método de classe (`@classmethod`):** ligado à classe, e não a um objeto. Recebe automaticamente a própria classe como primeiro parâmetro (`cls`) e por isso pode acessar e modificar atributos de classe. Seu uso mais comum é como **método de fábrica**: cria e retorna objetos a partir de dados em outro formato. Usar `cls(...)` faz o método funcionar também em subclasses.
>
> **Método estático (`@staticmethod`):** não recebe nem o objeto (`self`) nem a classe (`cls`) automaticamente, só os parâmetros declarados. É uma função utilitária agrupada na classe por fazer parte do mesmo assunto.

---

## 7. Comparação com Java

| Tema | Python | Java |
|---|---|---|
| Método estático | `@staticmethod` | `static` |
| Método de classe | `@classmethod`, que recebe `cls` e respeita subclasses | Não existe equivalente direto. O mais próximo é um método `static` de fábrica, que não sabe qual subclasse o chamou |
| Fábrica | `Pessoa.criar_a_partir_data_nascimento(...)` | `Pessoa.fromBirthDate(...)` (`static`), ex.: `LocalDate.of(...)` |
| Criar objeto | `Pessoa("Ana", 21)` | `new Pessoa("Ana", 21)` |
| Construtor | `__init__` (inicializador, quem aloca é `__new__`) | Construtor com o nome da classe |
| Data | `datetime.date` | `java.time.LocalDate` |
| Idade entre datas | Cálculo manual (ver seção 4) | `Period.between(nascimento, hoje).getYears()` |

---

## 8. Tabela-resumo

| | Instância | Classe | Estático |
|---|---|---|---|
| Decorador | — | `@classmethod` | `@staticmethod` |
| Recebe automaticamente | `self` | `cls` | Nada |
| Acessa dados do objeto | Sim | Não | Não |
| Acessa ou modifica atributos de classe | Sim (`type(self)` ou nome da classe) | Sim (`cls.x`) | Só pelo nome da classe, sem flexibilidade |
| Chamado por | Objeto | Classe (ou objeto) | Classe (ou objeto) |
| Uso típico | Comportamento do objeto | Método de fábrica, contadores | Validações e conversões |
| Exemplo no guia | `__str__` | `criar_a_partir_data_nascimento` | `e_maior_idade`, `calcular_idade` |