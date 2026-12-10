# Métodos de Dicionários em Python (`dict`)

Este guia é uma referência de consulta para os métodos de dicionário em Python, com foco em testes automatizados e validação de dados de API. Para a base do tema, veja [Dicionario.md](Dicionario.md).

## Sumário

1. [Tabela resumo dos principais métodos](#1-tabela-resumo-dos-principais-métodos)
2. [Detalhamento e armadilhas comuns](#2-detalhamento-e-armadilhas-comuns)
   - [Leitura segura: `.get()` versus `[]`](#21-leitura-segura-get-versus-)
   - [Visualização e iteração: `.keys()`, `.values()` e `.items()`](#22-visualização-e-iteração-keys-values-e-items)
   - [Inserção e atualização: `.update()` e `.setdefault()`](#23-inserção-e-atualização-update-e-setdefault)
   - [Remoção: `.pop()`, `.popitem()`, `del` e `.clear()`](#24-remoção-pop-popitem-del-e-clear)
   - [Cópia rasa e `dict.fromkeys()`](#25-cópia-rasa-e-dictfromkeys)
3. [Código prático para teste de software](#3-código-prático-para-teste-de-software)
   - [Versão corrigida](#31-versão-corrigida)
   - [Versão original e o erro de ordem](#32-versão-original-e-o-erro-de-ordem)
4. [Resumo](#4-resumo)

## 1. Tabela resumo dos principais métodos

| Método | O que faz | Retorno | Comportamento se a chave não existir / observação |
|---|---|---|---|
| `.get(chave, padrao=None)` | Busca o valor da chave sem gerar exceção | Valor correspondente, ou `padrao` (`None` por omissão) | Não gera `KeyError`. Permite um valor padrão |
| `.keys()` | Fornece uma visão com todas as chaves | Objeto `dict_keys` | Reflete alterações feitas no dicionário |
| `.values()` | Fornece uma visão com todos os valores | Objeto `dict_values` | Reflete alterações; não é indexável diretamente |
| `.items()` | Fornece uma visão com os pares `(chave, valor)` | Objeto `dict_items` | Ideal para iterar e desempacotar pares |
| `.update(outro_dict)` | Mescla os pares de outro dicionário, sobrescrevendo chaves em conflito | `None` (altera o próprio dicionário) | Adiciona novas chaves e atualiza as existentes |
| `.setdefault(chave, padrao=None)` | Retorna o valor atual; se a chave não existir, insere `chave: padrao` | Valor existente, ou `padrao` | Garante o campo sem sobrescrever dados já existentes |
| `.pop(chave[, padrao])` | Remove a chave e retorna o valor | Valor removido | `KeyError` se a chave não existir e `padrao` não for informado |
| `.popitem()` | Remove e retorna o último par inserido (LIFO) | Tupla `(chave, valor)` | `KeyError` se o dicionário estiver vazio |
| `.copy()` | Cria uma cópia rasa (*shallow copy*) | Novo `dict` | Não copia recursivamente estruturas aninhadas mutáveis |
| `.clear()` | Remove todos os elementos | `None` (altera o próprio dicionário) | O dicionário fica como `{}`, na mesma referência |
| `dict.fromkeys(iteravel, valor=None)` | Cria um dicionário com as chaves do iterável | Novo `dict` | Todas as chaves compartilham a mesma instância do valor |

## 2. Detalhamento e armadilhas comuns

### 2.1 Leitura segura: `.get()` versus `[]`

O acesso direto, como `pessoa["cpf"]`, gera `KeyError` se o campo não existir, e a execução do caso de teste para naquele ponto.

A leitura com `pessoa.get("cpf")` retorna `None` nessa situação. Para um valor padrão, use `pessoa.get("cpf", "Não informado")`.

Em asserções de contrato de API, use `[]` quando a ausência da chave for uma quebra obrigatória do esquema. Use `.get()` para campos opcionais, sem interromper o fluxo de testes.

### 2.2 Visualização e iteração: `.keys()`, `.values()` e `.items()`

* `for k in d:` percorre apenas as chaves.
* `for chave, valor in d.items():` percorre os pares, com desempacotamento direto.
* As visões (`dict_keys`, `dict_values`, `dict_items`) acompanham o dicionário original: qualquer alteração em `d` aparece nelas. Para uma captura estática, converta com `list(d.keys())`.

### 2.3 Inserção e atualização: `.update()` e `.setdefault()`

* `.update()` é o método mais útil para montar payloads de teste: você parte de um modelo base e aplica alterações pontuais, como valores nulos, strings vazias ou tipos inválidos.
* `.setdefault()` garante que uma coleção exista, como uma lista de erros por módulo, sem sobrescrever o que já foi preenchido em passos anteriores.

### 2.4 Remoção: `.pop()`, `.popitem()`, `del` e `.clear()`

* `.pop("chave")` remove o campo e devolve o valor, útil para validação. Para evitar erro quando a chave já tiver sido removida, use `d.pop("chave", None)`.
* `.popitem()` remove e devolve o último par inserido. A ordem de inserção é preservada desde o Python 3.7.
* `del d["chave"]` remove a entrada sem devolver o valor, e gera `KeyError` se a chave não existir.
* `.clear()` esvazia o dicionário mantendo a mesma referência, útil quando o objeto é compartilhado entre fixtures.

### 2.5 Cópia rasa e `dict.fromkeys()`

* `d2 = d1` não copia nada: as duas variáveis apontam para o mesmo dicionário, e alterar `d2` altera `d1`. Para uma cópia independente no primeiro nível, use `d2 = d1.copy()`.
* Em dicionários com listas ou sub-dicionários, o `.copy()` mantém esses objetos internos compartilhados. Para copiar tudo, use `copy.deepcopy()`, do módulo `copy`.
* `dict.fromkeys(["nome", "email", "status"], None)` cria rapidamente um modelo com valores zerados.

Cuidado com o valor padrão em `dict.fromkeys`: se ele for mutável, como uma lista, todas as chaves apontam para a mesma lista.

## 3. Código prático para teste de software

O código abaixo mostra os métodos em um fluxo de teste com payloads, respostas de API, relatórios e limpeza.

### 3.1 Versão corrigida

Na versão original, a linha que lê `resposta_api` aparecia antes da definição dessa variável, o que gera `NameError`. Na versão abaixo, a simulação da resposta foi movida para antes da leitura dos campos. Nenhuma outra linha foi alterada.

```python
"""
SPSkills - Automação e Qualidade de Software
Exemplo prático de manipulação de dicionários em pipelines de teste.
"""

# 1. Molde de payload inicial e base estável para requisições
template_chaves = ["usuario", "email", "perfil", "ambiente"]
payload_molde = dict.fromkeys(template_chaves, "NÃO_CONFIGURADO")

payload_base = {
    "usuario": "qa_tester",
    "email": "qa@spskills.com.br",
    "perfil": "ADMIN",
    "ativo": True
}

# 2. Cópia rasa e update para criação de cenários de teste isolados
payload_cenario_negativo = payload_base.copy()
payload_cenario_negativo.update({
    "email": "email_invalido_sem_arroba",
    "perfil": "VISITANTE"
})

# 3. Simulação de resposta de API e leitura segura de campos opcionais (.get)
resposta_api = {
    "status_code": 200,
    "mensagem": "Registro processado com sucesso",
    "tempo_resposta_ms": 142
    # 'token_sessao' e 'erros' não foram enviados
}

token = resposta_api.get("token_sessao", "TOKEN_AUSENTE")
erros_detectados = resposta_api.get("erros", [])
assert token == "TOKEN_AUSENTE", "Falha de validação: token deveria ser opcional/ausente."

# 4. Agrupamento de inconsistências por suíte com .setdefault()
relatorio_testes = {}

def registrar_ocorrencia(suite: str, detalhe: str):
    # Garante que a suíte tenha uma lista associada sem sobrescrever registros prévios
    relatorio_testes.setdefault(suite, []).append(detalhe)

registrar_ocorrencia("Autenticacao", "Timeout na chamada SSO")
registrar_ocorrencia("Autenticacao", "Token expirado antes da asserção")
registrar_ocorrencia("Cadastro", "Mascara de CPF rejeitada")

# 5. Auditoria de dados com .keys(), .values() e .items()
chaves_obrigatorias = {"usuario", "email", "perfil"}
assert chaves_obrigatorias.issubset(payload_base.keys()), "Payload base carece de chaves obrigatórias."

print("[STATUS DOS DADOS]")
for campo, valor in payload_base.items():
    print(f"Campo: {campo.ljust(10)} | Valor: {valor}")

# 6. Manipulações de descarte e encerramento (.pop, .popitem, .clear)
# Remove campo sensível para logging seguro
email_removido = payload_cenario_negativo.pop("email", None)

# Extrai o último parâmetro adicionado para validação pontual
ultimo_item = payload_cenario_negativo.popitem()

# Liberação de memória ao concluir o ciclo de testes
payload_cenario_negativo.clear()
assert len(payload_cenario_negativo) == 0, "O dicionário deveria estar completamente vazio."

print("Relatório:", relatorio_testes)
print("email_removido:", email_removido, "| ultimo_item:", ultimo_item)
print("Resposta sem token -> token:", token, "| erros:", erros_detectados)
```

Saída esperada:

```text
[STATUS DOS DADOS]
Campo: usuario    | Valor: qa_tester
Campo: email      | Valor: qa@spskills.com.br
Campo: perfil     | Valor: ADMIN
Campo: ativo      | Valor: True
Relatório: {'Autenticacao': ['Timeout na chamada SSO', 'Token expirado antes da asserção'], 'Cadastro': ['Mascara de CPF rejeitada']}
email_removido: email_invalido_sem_arroba | ultimo_item: ('ativo', True)
Resposta sem token -> token: TOKEN_AUSENTE | erros: []
```

### 3.2 Versão original e o erro de ordem

O trecho original, na ordem em que foi enviado, lança o seguinte erro ao executar:

```text
NameError: name 'resposta_api' is not defined
```

A causa é que a leitura de `resposta_api.get(...)` acontece antes da linha que cria `resposta_api`. Python executa as linhas de cima para baixo, então a variável ainda não existe nesse ponto.

Regra prática: defina a variável antes de usá-la, mesmo que o uso esteja mais perto do topo do arquivo na sua leitura.

## 4. Resumo

| Necessidade | Método | Observação |
|---|---|---|
| Ler sem erro | `d.get(chave, padrao)` | Padrão para campos opcionais |
| Ler obrigatório | `d[chave]` | `KeyError` quebra o contrato |
| Percorrer pares | `d.items()` | Desempacotamento `chave, valor` |
| Mesclar | `d.update(outro)` | Sobrescreve chaves em conflito |
| Inicializar sem sobrescrever | `d.setdefault(chave, padrao)` | Bom para agrupar listas |
| Remover e usar | `d.pop(chave, None)` | Com padrão, não gera erro |
| Remover o último | `d.popitem()` | Devolve `(chave, valor)` |
| Copiar | `d.copy()` | Cópia rasa; use `deepcopy` para aninhados |
| Esvaziar | `d.clear()` | Mantém a referência |
| Criar modelo | `dict.fromkeys(chaves, valor)` | Cuidado com valores mutáveis |