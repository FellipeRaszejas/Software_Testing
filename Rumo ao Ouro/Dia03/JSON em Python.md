# JSON em Python: codificar e decodificar

Fonte: [documentação oficial do módulo `json`](https://docs.python.org/pt-br/3/library/json.html). Os códigos da pasta `scripts/json` foram testados no **Python 3.10**, a versão da prova.

## 1. O que é JSON

JSON (*JavaScript Object Notation*) é um **formato de texto** para guardar e trocar dados. É a língua em que APIs conversam: o body que o Postman mostra é JSON.

```json
{"nome": "Ana", "idade": 20, "aprovado": true, "notas": [7, 9]}
```

Parece um dict do Python, mas **é só texto**. Para o Python usar esses dados, alguém precisa traduzir.

## 2. As duas direções

| Direção | Nome técnico | Função | Exemplo |
|---|---|---|---|
| Python → texto JSON | **Codificar** (*encode*), ou **serializar** | `dumps` e `dump` | Enviar dados para uma API, salvar em arquivo |
| Texto JSON → Python | **Decodificar** (*decode*), ou **desserializar** | `loads` e `load` | Ler a resposta de uma API, ler um arquivo |

Comparação: é como **embalar** um objeto para o correio e **desembalar** na chegada. O conteúdo é o mesmo, mas embalado ele não se usa: só se transporta.

## 3. As quatro funções

| Função | Recebe | Devolve | Lembrete |
|---|---|---|---|
| `json.dumps(obj)` | Objeto Python | **Texto** (`str`) | **s** de *string* |
| `json.loads(texto)` | **Texto** (`str`) | Objeto Python | **s** de *string* |
| `json.dump(obj, arquivo)` | Objeto Python e arquivo aberto | Nada: escreve no arquivo | Sem **s**: arquivo |
| `json.load(arquivo)` | Arquivo aberto | Objeto Python | Sem **s**: arquivo |

**Gatilho:** com **s**, trabalha com **string**. Sem **s**, trabalha com **arquivo**. `dump` **sai** do Python, `load` **entra** no Python.

## 4. A tabela de tradução

| Python | JSON | Volta como |
|---|---|---|
| `dict` | objeto `{}` | `dict` |
| `list` | array `[]` | `list` |
| `tuple` | array `[]` | **`list`** |
| `str` | string, **só com aspas duplas** | `str` |
| `int`, `float` | número | `int`, `float` |
| `True`, `False` | `true`, `false` | `True`, `False` |
| `None` | `null` | `None` |

**Três armadilhas** (script 03):

1. **Tupla volta como lista.** JSON não tem tupla.
2. **Chave de objeto JSON é sempre texto.** Um dict com a chave `10` volta com a chave `"10"`. Por isso, ida e volta nem sempre devolvem o mesmo dict.
3. **Aspas simples não são JSON.** `{'nome': 'Ana'}` dá erro ao decodificar. Escrever `True` com maiúscula também.

## 5. Formatar o texto gerado

Opções de `dumps` e `dump` (script 04):

| Parâmetro | O que faz | Quando usar |
|---|---|---|
| `ensure_ascii=False` | Mantém acentos. Sem ele, `é` vira `\u00e9` | Sempre que houver português |
| `indent=4` | Quebra linhas e recua 4 espaços por nível | Arquivos que pessoas vão ler |
| `sort_keys=True` | Ordena as chaves | Comparar dois JSON |
| `separators=(",", ":")` | Tira os espaços | Texto mais curto possível |

## 6. Arquivos: `dump` e `load`

Scripts 05 e 06. Sempre com `with`, que fecha o arquivo sozinho, e `encoding="utf-8"`, para os acentos.

```python
with open(caminho, "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=2)

with open(caminho, "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
```

Na pasta da prova, `test/data/json` guarda dados de teste em JSON, e o `conftest.py` indica arquivos assim para testes guiados por dados. É lá que o `load` aparece.

## 7. JSON inválido: `JSONDecodeError`

Script 07. Quando o texto não é JSON válido, `loads` e `load` lançam `json.JSONDecodeError`.

- Ele é **filho de `ValueError`**. Um `except ValueError` também o captura, pela mesma hierarquia de `ValueError` e `Exception`.
- Ele traz o local exato do problema:

| Atributo | O que diz |
|---|---|
| `erro.msg` | O motivo |
| `erro.lineno` | A linha |
| `erro.colno` | A coluna |

As mensagens mais comuns:

| Mensagem | Causa provável |
|---|---|
| `Expecting property name enclosed in double quotes` | Aspas simples, ou vírgula sobrando antes do `}` |
| `Expecting value` | Texto vazio, `True` com maiúscula, valor faltando |

## 8. Tipos que o JSON não conhece

Scripts 08 e 09. Uma data (`date`) não tem tradução. Sem ajuda, `dumps` lança `TypeError: Object of type date is not JSON serializable`.

| Direção | Parâmetro | O que faz |
|---|---|---|
| Codificar | `default=funcao` | Recebe cada objeto desconhecido e devolve algo que o JSON conhece, como texto |
| Decodificar | `object_hook=funcao` | Recebe cada `dict` lido e devolve o que deve ficar no lugar |

Passe a **função sem parênteses**: quem chama é o `json`, uma vez para cada objeto.

## 9. Ligação com o que já estudei

| Onde | O que é |
|---|---|
| Postman: `pm.response.json()` | O mesmo que `json.loads(body)` |
| pytest: `pytest.raises(json.JSONDecodeError)` | Testar que um texto inválido é recusado (script 10) |
| FastAPI | Faz `loads` do body sozinho, e o schema valida o resultado. JSON malformado vira **422** |

## 10. Segurança

- **Nunca use `eval`** para ler JSON. `eval` executa código Python. `json.loads` só lê dados.
- A documentação avisa: JSON de fonte não confiável pode consumir muita CPU e memória. Limite o tamanho do que aceita.

## 11. Versões: o que a página mostra e o 3.10 não tem

A página oficial é da versão mais nova do Python. Estes itens **não existem no 3.10**:

| Item | Desde |
|---|---|
| Parâmetro `array_hook`, por exemplo para devolver tuplas | 3.15 |
| Tipo `frozendict` | 3.15 |
| Comando `python -m json` | 3.14. No 3.10, use `python -m json.tool arquivo.json` |

Todo o resto deste documento funciona no 3.10.

## 12. Os scripts para copiar

Na pasta `scripts/json`. Cada um tem comentários numerados e a saída esperada no fim.

| Script | Assunto |
|---|---|
| `01_dumps_python_para_texto.py` | Codificar |
| `02_loads_texto_para_python.py` | Decodificar e navegar no resultado |
| `03_tabela_de_conversao.py` | As três armadilhas |
| `04_formatar_a_saida.py` | `ensure_ascii`, `indent`, `sort_keys`, `separators` |
| `05_dump_salvar_em_arquivo.py` | Gravar em arquivo |
| `06_load_ler_de_arquivo.py` | Ler de arquivo. Rode o 05 antes |
| `07_json_invalido_e_erros.py` | `JSONDecodeError`, linha e coluna |
| `08_default_tipos_sem_traducao.py` | Datas ao codificar |
| `09_object_hook_ao_ler.py` | Datas ao decodificar |
| `test_10_json_com_pytest.py` | Testar com pytest. Esperado: 4 passed |

**Como treinar:** digite cada um olhando, rode e compare com a saída esperada. Antes de rodar, diga em voz alta o que vai aparecer. Depois, cubra o código e responda: entra o quê, sai o quê, e qual das quatro funções usei?
