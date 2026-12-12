# Herança em Python: Simples e Múltipla

Este guia explica como uma classe filha reaproveita atributos e métodos de uma classe pai, como funciona a herança simples e a herança múltipla em Python, o papel do `super()` e a ordem de resolução de métodos (MRO). O exemplo usa um `Usuario` como base para `Aluno` e `Adm`.

## Sumário

1. [O que é herança](#1-o-que-é-herança)
2. [Herança simples](#2-herança-simples)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
   - [O papel do `super()`](#22-o-papel-do-super)
3. [Herança múltipla](#3-herança-múltipla)
   - [Ordem de resolução: MRO](#31-ordem-de-resolução-mro)
   - [Conflito de nomes](#32-conflito-de-nomes)
4. [Comparação com Java](#4-comparação-com-java)
5. [Aplicação em testes de software](#5-aplicação-em-testes-de-software)
6. [Código prático](#6-código-prático)
7. [Resumo](#7-resumo)

## 1. O que é herança

A herança permite que uma classe filha, ou subclasse, reaproveite os atributos e métodos de uma classe pai, ou superclasse. A filha adiciona o que é próprio dela, ou especializa o que herdou.

Por exemplo, `email` e `senha` são comuns a todos os usuários. Essas informações ficam em `Usuario`, e as subclasses `Aluno` e `Adm` herdam esses campos. Apenas `Aluno` tem `nota`, então esse campo fica na própria classe `Aluno`. Assim, o código comum não é duplicado, e as particularidades ficam isoladas.

## 2. Herança simples

Na herança simples, uma classe herda de apenas uma classe base:

```python
class Filha(Pai):
    ...
```

O nome da classe é seguido de dois-pontos `:`. Sem eles, o Python gera `SyntaxError`.

### 2.1 Exemplo cotidiano

Pense em uma planta-base de apartamento. Todos os apartamentos do prédio têm sala, cozinha e banheiro. Um apartamento específico herda essa estrutura e acrescenta o que é só dele, como uma varanda. A planta-base não precisa ser refeita para cada unidade.

### 2.2 O papel do `super()`

Dentro da classe filha, `super().__init__(...)` chama o construtor da classe pai. Isso inicializa primeiro o que é comum, e depois a filha configura seus atributos específicos:

```python
class Aluno(Usuario):
    def __init__(self, email: str, senha: str, nota: float = 0.0):
        super().__init__(email, senha)  # inicializa email e senha, vindos de Usuario
        self.nota = nota                # atributo próprio de Aluno
```

Sem o `super().__init__(...)`, os atributos de `Usuario` não seriam criados no objeto `Aluno`.

## 3. Herança múltipla

Na herança múltipla, uma classe herda de duas ou mais classes ao mesmo tempo:

```python
class C(A, B):
    ...
```

### 3.1 Ordem de resolução: MRO

Quando um método é chamado, o Python procura o método seguindo a **MRO** (*Method Resolution Order*). A ordem é definida por um algoritmo chamado C3 e leva em conta a ordem em que as classes aparecem na herança. Para ver a ordem de uma classe, use `Classe.__mro__`:

```python
class C(A, B):
    pass

print([k.__name__ for k in C.__mro__])  # ['C', 'A', 'B', 'object']
```

### 3.2 Conflito de nomes

Se duas classes pai tiverem um método com o mesmo nome, a ordem na herança define qual deles é usado:

```python
class A:
    def quem(self): return "A"

class B:
    def quem(self): return "B"

class C(A, B): pass
class D(B, A): pass

C().quem()  # 'A'
D().quem()  # 'B'
```

Na dúvida sobre qual método será chamado, consulte `__mro__`.

## 4. Comparação com Java

Java não permite herança múltipla de classes: `extends` aceita apenas uma classe pai. Para combinar contratos de várias fontes, Java usa interfaces com `implements`.

Python aceita herança múltipla diretamente na declaração da classe. Isso dá flexibilidade, mas exige cuidado para não criar hierarquias confusas ou conflitos de nomes.

| Aspecto | Java | Python |
|---|---|---|
| Herança de classes | Uma classe pai (`extends`) | Uma ou mais classes pai |
| Múltiplos contratos | Interfaces (`implements`) | Herança múltipla direta |
| Construtor da pai | `super(...)` | `super().__init__(...)` |
| Resolução de conflito | Não há conflito de classes | Pela ordem em `class C(A, B)` e pela MRO |

## 5. Aplicação em testes de software

* **Reaproveitamento de massa e de objetos de serviço:** uma classe base de usuário ou de cliente HTTP concentra credenciais e autenticação, e as subclasses representam perfis específicos, como `Aluno` ou `Admin`, sem repetir o setup.
* **Testes de regra específica:** o comportamento comum é testado na classe base, e as regras de nota são testadas apenas em `Aluno`, e as de permissão em `Adm`.
* **Cuidado com herança múltipla:** se duas classes pai tiverem métodos com o mesmo nome, a ordem define qual será usado. Consulte `__mro__` quando houver dúvida.

## 6. Código prático

O código abaixo pode ser executado no terminal ou no REPL. Ele mostra herança simples com `super()`, uma herança múltipla com mixins e a ordem de resolução.

```python
# 1. Herança simples: Usuario como classe base
class Usuario:
    def __init__(self, email: str, senha: str):
        self.email = email
        self.senha = senha

    def autenticar(self, senha_digitada: str) -> bool:
        return self.senha == senha_digitada


class Aluno(Usuario):
    def __init__(self, email: str, senha: str, nota: float = 0.0):
        super().__init__(email, senha)
        self.nota = nota

    def aprovado(self) -> bool:
        return self.nota >= 6.0


class Adm(Usuario):
    def __init__(self, email: str, senha: str, nivel_acesso: str = "TOTAL"):
        super().__init__(email, senha)
        self.nivel_acesso = nivel_acesso


aluno = Aluno("aluno@escola.com", "1234", nota=8.5)
adm = Adm("admin@escola.com", "admin123")

assert aluno.autenticar("1234") is True
assert aluno.aprovado() is True
assert not hasattr(adm, "nota")  # Apenas Aluno possui 'nota'


# 2. Herança múltipla: combinando comportamentos em uma classe filha
class MixinLogAuditoria:
    def registrar_acao(self, acao: str) -> str:
        return f"[AUDIT {self.email}] {acao}"


class MixinExportacao:
    def exportar_formato(self) -> str:
        return "CSV"


class CoordenadorRelator(Usuario, MixinLogAuditoria, MixinExportacao):
    pass


coord = CoordenadorRelator("coord@escola.com", "coord999")
assert coord.autenticar("coord999") is True
assert coord.registrar_acao("Gerou relatório") == "[AUDIT coord@escola.com] Gerou relatório"
assert coord.exportar_formato() == "CSV"
print("Ordem de resolução (MRO):", [cls.__name__ for cls in CoordenadorRelator.__mro__])
```

Saída esperada:

```text
Ordem de resolução (MRO): ['CoordenadorRelator', 'Usuario', 'MixinLogAuditoria', 'MixinExportacao', 'object']
```

O `CoordenadorRelator` herda `autenticar()` de `Usuario`, e os métodos `registrar_acao()` e `exportar_formato()` dos mixins. O mixin `MixinLogAuditoria` usa `self.email`, que foi criado por `Usuario`. Por isso, a ordem das classes importa, e os atributos vindos da classe pai precisam estar disponíveis no objeto.

### 6.1 Casos extras de verificação

```python
# Nota abaixo da média: aprovado é False
print("Aluno com nota 5:", Aluno("x@escola.com", "1", nota=5.0).aprovado())  # False

# Adm recebe o nível padrão e não tem nota
print("Nível de acesso do Adm:", adm.nivel_acesso)  # TOTAL
```

## 7. Resumo

| Conceito | Sintaxe | Observação |
|---|---|---|
| Herança simples | `class Filha(Pai):` | Dois-pontos obrigatórios |
| Herança múltipla | `class C(A, B):` | Ordem define a prioridade |
| `super().__init__` | Dentro da filha | Inicializa atributos da pai |
| MRO | `C.__mro__` | Ordem de busca dos métodos |
| Conflito de nomes | Mesmo método em A e B | Vence o primeiro na ordem |
| Mixin | Classe pequena com comportamento extra | Usada para combinar funções |