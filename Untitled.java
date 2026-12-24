Você já domina REST; hoje é só traduzir para Python:

- `requests.post(url, json={...})` → corpo JSON
- `requests.get(url, params={...})` → query string
- `resp.status_code`, `resp.json()`
- Os 3 níveis da prova: **status** (`== 201`), **corpo** (`resp.json()["success"] is True`), **regra** (ex.: pasta duplicada tem que ser recusada)


Fazer uma request é bem simples
import requests
Já está funcionando, basta buscar alguma página agora (e de preferencia guardar em uma variavel)

github = requests.get('https://api.github.com/events')
Agora, temos um Responseobjeto chamado github e podemos obter todas as informações de que precosamos a partir desse objeto.
A API simples do request significa que todas as formas de requisição HTTP são igualmente intuitivas. Por exemplo, veja como fazer uma requisição HTTP POST:

github = request.post('https://httpbin.org/post', data={'key': 'value'})
Todos os outros tipos de requisições são extremamente semelhantes. Veja:
r = requests.put('https://httpbin.org/put', data={'key': 'value'})
r = requests.delete('https://httpbin.org/delete')
r = requests.head('https://httpbin.org/get')
r = requests.options('https://httpbin.org/get')

Passando paramrtros em URLs
Frequemente você irá precisar enviar alguma tipo de dado na string de consulta da UR. Se você estivesse construindo a URL manualmente, esses dados seriam fonecidos como pares chave/valor na URL após um ponto de interrogação, por exemplo, '/' ttpbin.org/get?key=val.
O request permite que você forneça esses argumentos como um dicionario de strings, usando o params argumento de palavra chave 'arguments'. Por exemplo, se você quisesse passar a 'key' key1 = value1 e key2 = value2 para para `/` httpbin.org/get, você usaria o seguinte código:

payload = {'key1': 'value1', 'key2': 'value2'}
r = requests.get('https://httpbin.org/get', params=payload)

Observe que qualquer chave do dicionario cujo o valor seja nulo (none), não será adicionado a string de consulta da URL. Você,também pode passar uma lista como valor
                                     #lista aqui []
payload = {'key1': 'value1', 'key2': ['value2', 'value3']}
r = requests.get('https://httpbin.org/get', params=payload)
print(r.url)
#https://httpbin.org/get?key1=value1&key2=value2&key2=value3

Conteúdo da resposta:
Não entendi esse trecho
--------------------------------------
Podemos ler o conteúdo da resposta do servidor. Considere novamente a linha do tempo do GitHub:

import requests

r = requests.get('https://api.github.com/events')
r.text
'[{"repository":{"open_issues":0,"url":"https://github.com/...
As solicitações decodificarão automaticamente o conteúdo do servidor. A maioria dos conjuntos de caracteres Unicode são decodificados sem problemas.
--------------------------------------
Ao fazer uma requisição, request tenta adivinhar a codificação da resposta com base nos cabeçalhos HTTP. A codificação de texto estimada pelo Requests é usada quando você passa o contéudo r.text. Você pode descobrir qual codificação o request está usando e alterá-la através da r.encoding propriedade

r.encoding
'utf-8'
r.encoding = 'ISO-8859-1'


Se você alterar a codificação, o request usará um novo valor r.encoding sempre que você chamar r.text. Você pode querer fazer isso em qualquer situação em que possa aplicar uma lógica especial para determinar qual será a codificação do contéudo. Por exemplo: HTML e XML tem a capacidade de especificar sua codificação no corpo do arquivo. Em situações como essa, você deve usar ` r.content.encoding` para encontrar a codificação e, em seguida, definir `.encoding` r.encoding. Isso permitirá que você use ` r.text.encoding` com a codificação correta.

O request também usurá codificações personalizadas caso você precise delas. Se você criou sua própria codificação e a registrou no codecs módulo, basta usar o nome do codec valor r.encoding, o request cuidará da decodificação para voxê

Fiquei confuso no meio do caminho:
O que é a codificação e decodificação
o que é o codecs
o que é o encoding, text,content?

Sei que são referentes ao contéudo da resposta mas não consigo vizualiza-los, novamente se quiser tirar print para exibir de certa forma sinta-se livre

Conteúdo da resposta binaria
Você também pode acessar o corpo da resposta em bytes, para solicitações que não sejam de texto
github.content
b'[{"repository":{"open_issues":0,"url":"https://github.com/...
Os códigos de codificação de gzip transferencia deflate são decoficados automaticamente para você

A br codificação de transferencia é decodificada automaticamente se uma biblioteca brotli, como brotli ou brotlicffi, estiver instalada.

Por exemplo, para criar uma imagem a partir de dados binários retornados por uma solicitação, você pode usar o seguinte código:

from PIL import Image
from io import BytesIO

image = Image.open(BytesIO(r.content))

Conteúdo da resposta em JSON:
existe um decodifcador JSON integrado, caso você trabalhando com dados JSON:
import requests

variavel = requests.get('https://api.github.com/events')
variavel.json()
[{'repository': {'open_issues': 0, 'url': 'https://github.com/...

O que acontece se falhar também não está tão claro em minha mente
Caso a decodificação JSON falhe variavel.json() uma excessão é lançada. Por exemplo: se a resposta retornar um código 204 (Sem conteúdo) ou se a resposta contiver JSON inválido, a tentativa de variavel.json decodificação resultará em um exceçaõ encapsulada proporciona interoperabilidade para multiplas execeções que podem ser lançadas por diferentes versões do python e bibliotecas de serialização JSON.
É importante observar que o sucesso da chamada variavel.json() não indica necessariamente o sucesso da resposta. Alguns servidores podem retornar um objeto JSON em caso de falha na resposta(por exemplo: detalhes de erro com HTTP 500) esse JSON será decodificado e retornado. Para verificar se uma requisição foi bem-sucedida:
use `get_request_before_success()` r.raise_for_status()ou verifique se o r.status_coderesultado é o esperado.

Conteúdo da resposta bruta
O que é a socket do servidor e como ela será usada em minha prova? E para que eu iria querer obter essa resposta?
Caso você queria obter a resposta bruta do socket do servidor, é possivel acessa-la. Pra isso certifique-se de definir `$_SOFTWARE_RESPONDING` stream=True
Na sua requisição inicial. Feito isso, você poderá realizar o seguinte procedimento
socket = requests.get('https://api.github.com/events', stream=True)

socket.raw
<urllib3.response.HTTPResponse object at 0x101194810>

socket.raw.read(10)
b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03'
Em geral, porém, você deve usar um padrão como este para salvar o que está sendo transmitido em um arquivo:

with open(filename, 'wb') as fd:
    for chunk in r.iter_content(chunk_size=128):
        fd.write(chunk)
        #Como assim download? Podemos fazer instalações por request também?
O uso do `stream` Response.iter_contentlidará com grande parte do que você teria que lidar ao usar o `stream` Response.rawdiretamente. Ao transmitir um download, o método acima é a forma preferida e recomendada de obter o conteúdo. Observe que o valor de `n` chunk_sizepode ser ajustado livremente para um número que melhor se adapte aos seus casos de uso.
Aviso: Uma observação importante sobre o uso de `transfer` Response.iter_contentem vez de `from` Response.raw: ` Response.iter_contentfrom` decodificará automaticamente as gzipcodificações deflate de transferência. `from` Response.rawé um fluxo bruto de bytes – não transforma o conteúdo da resposta. Se você realmente precisar acessar os bytes como foram retornados, use `from` Response.raw.

Cabeçalhos personalizados
Se você quiser adicionar cabeçalhos HTTP a uma solicitação, basta passar um parâmetro dict para ela em headers
Por exemplo: Não especifica,emte nosso agente de usuário no exemplo anterior:
url = 'https://api.github.com/some/endpoint'
headers = {'user-agent': 'my-app/0.0.1'}

r = requests.get(url, headers=headers)

Explique cada campo
---------------------------------
Observação: Os cabeçalhos personalizados tem menos precedência do que fontes de informação mais específicas. Exemplo:
Os cabeçalhos de autorização definidos com `headers=` serão sobrescritos se as credenciais forem especificadas em `<credentials>` .netrc, que por sua vez serão sobrescritas pelo auth= parâmetro `<credentials>`. As solicitações procurarão o arquivo `.netrc` em `~/.netrc` , `~/_netrc` ou no caminho especificado pela variável de ambiente `NETRC` . Consulte os detalhes em autenticação netrc .
Os cabeçalhos de autorização serão removidos se você for redirecionado para um servidor externo.

Os cabeçalhos Proxy-Authorization serão substituídos pelas credenciais de proxy fornecidas na URL.

Os cabeçalhos Content-Length serão substituídos quando pudermos determinar o comprimento do conteúdo.
---------------------------------
Além disso, o request não altera seu comportamento com base nos cabeçalhos personalizados especificos. Os cabeçalhos são simplesmente repassados para a requisição final.
Que tipos são esses?
Observação: Todo os valores de cabeçalho devem ser do tipo  `string` string, `bytestring` ou `unicode`. Embora permitido, recomenda-se evitar o uso de valores de cabeçalho `unicode`.

Requisições POST mais complexas:
Por que essa requisição é mais complexa? 
Normalmente, você deseja enviar dados codificados em formulário — de forma semelhante a um formulário HTML. Para fazer isso, basta passar um dicionário como dataargumento. Seu dicionário de dados será automaticamente codificado em formulário quando a solicitação for feita.

payload = {'key1': 'value1', 'key2': 'value2'}

r = requests.post('https://httpbin.org/post', data=payload)
print(r.text)
{
  ...
  "form": {
    "key2": "value2",
    "key1": "value1"
  },
  ...
}
O dataargumento também pode ter múltiplos valores para cada chave. Isso pode ser feito criando datauma lista de tuplas ou um dicionário com listas como valores. Isso é particularmente útil quando o formulário possui múltiplos elementos que utilizam a mesma chave:

payload_tuples = [('key1', 'value1'), ('key1', 'value2')]
r1 = requests.post('https://httpbin.org/post', data=payload_tuples)
payload_dict = {'key1': ['value1', 'value2']}
r2 = requests.post('https://httpbin.org/post', data=payload_dict)
print(r1.text)
{
  ...
  "form": {
    "key1": [
      "value1",
      "value2"
    ]
  },
  ...
}
# httpbin may embed non-deterministic metadata,
# so we only compare our submitted data here.
r1.json()['form'] == r2.json()['form']
True
Há momentos em que você pode querer enviar dados que não estejam codificados em formulário. Se você passar um `<form>` stringem vez de um `<form>` dict, esses dados serão enviados diretamente.

Por exemplo, a API v3 do GitHub aceita dados POST/PATCH codificados em JSON:

import json

url = 'https://api.github.com/some/endpoint'
payload = {'some': 'data'}

r = requests.post(url, data=json.dumps(payload))
Observe que o código acima NÃO adicionará o Content-Typecabeçalho (portanto, em particular, NÃO o definirá como application/json).

Se você precisar desse cabeçalho e não quiser codificá-lo dictmanualmente, também pode passá-lo diretamente usando o jsonparâmetro (adicionado na versão 2.4.2) e ele será codificado automaticamente:

url = 'https://api.github.com/some/endpoint'
payload = {'some': 'data'}
r = requests.post(url, json=payload)
Observe que o jsonparâmetro é ignorado se ` dataor` filesfor passado.


Explique o código do postman daqui: 
 Requests facilita o envio de arquivos codificados em Multipart:

url = 'https://httpbin.org/post'
files = {'file': open('report.xls', 'rb')}

r = requests.post(url, files=files)
r.text
{
  ...
  "files": {
    "file": "<censored...binary...data>"
  },
  ...
}
Você pode definir o nome do arquivo, o tipo de conteúdo e os cabeçalhos explicitamente:

url = 'https://httpbin.org/post'
files = {'file': ('report.xls', open('report.xls', 'rb'), 'application/vnd.ms-excel', {'Expires': '0'})}

r = requests.post(url, files=files)
r.text
{
  ...
  "files": {
    "file": "<censored...binary...data>"
  },
  ...
}
Se desejar, você pode enviar strings para serem recebidas como arquivos:

url = 'https://httpbin.org/post'
files = {'file': ('report.csv', 'some,data,to,send\nanother,row,to,send\n')}

r = requests.post(url, files=files)
r.text
{
  ...
  "files": {
    "file": "some,data,to,send\\nanother,row,to,send\\n"
  },
  ...
}
Caso você esteja enviando um arquivo muito grande como uma multipart/form-data requisição, talvez queira transmitir a requisição em fluxo contínuo. Por padrão, o sistema requestsnão oferece suporte a isso, mas existe um pacote separado que permite essa funcionalidade: o pacote `stream` requests-toolbelt. Consulte a documentação do pacote para obter mais detalhes sobre como utilizá-lo.

Para enviar vários arquivos em uma única solicitação, consulte a seção avançada .

Aviso
É altamente recomendável que você abra os arquivos em modo binário . Isso ocorre porque o Requests pode tentar fornecer o Content-Lengthcabeçalho para você e, se o fizer, esse valor será definido como o número de bytes do arquivo. Podem ocorrer erros se você abrir o arquivo em modo texto .


Códigos de status de respostas
Podemos verificar o código de status da resposta:

r = requests.get('https://httpbin.org/get')
r.status_code
200
O Requests também inclui um objeto de pesquisa de código de status integrado para facilitar a consulta:

r.status_code == requests.codes.ok
True
Se fizermos uma solicitação inválida (um erro 4XX do cliente ou uma resposta de erro 5XX do servidor), podemos reportá-la com Response.raise_for_status():
bad_r = requests.get('https://httpbin.org/status/404')
bad_r.status_code
404

bad_r.raise_for_status()
Traceback (most recent call last):
  File "requests/models.py", line 832, in raise_for_status
    raise http_error
requests.exceptions.HTTPError: 404 Client Error
Mas, como o nosso status_codefor rera 200, quando chamamos , raise_for_status()obtemos:

r.raise_for_status()
None