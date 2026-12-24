Aviso: Muitos trechos de código irão comparar algo automatizado com a algo feito manualmente, nesses momentos de comparação de código quero um do lado do outro. Assim
Exemplo de código manual | Exemplo automatizado

Separe em dois arquivos, se você ver que algo está fora do que a prova pode pedir deixa em um documento a parte, e o que for da prova, for conceito, tudo que irei utilizar pode manter aqui

Mínimo de conhecimento do dia:

class
__init__
self
@staticmethod sem self
métodos
class testAlgo sem herença
yield
conftest.py



Como funciona? Agrupar vários testes em uma turma 
Depois de desenvolver vários testes, você pode querer agrupá-los em uma classe. O pytest facilita a criação de uma classe contendo mais de um teste:

# content of test_class.py
class TestClass:
    def test_one(self):
        x = "this"
        assert "h" in x

    def test_two(self):
        x = "hello"
        assert hasattr(x, "check")


Comparar valores de um ponto fluatuante com pytest.approx:
Utilize pytest.approx() para omparar valores de ponto flutuante que podem ter pequenos erros de arredondamento
Isso evita a necessidade de verificações manuais de tolerância ou uso de funções math.isclosee funciona com escalares, listas e arrays NumPy.
Exemplo: Precisar estar em arquivos separados para funcionar o test de pytest?
import pytest


def test_sum():
    assert (0.1 + 0.2) == pytest.approx(0.3)

Solicitar um diretório temporário exclusivo para testes funcionais 
Pytest fornece argumentos de função/fixture integradados para solicitar recursos arbitrários, como um diretório exclusivo
No caso no meu entedimento dessa anotação: Cria um "cache (cache só por ser temporario)" para trabalhar algo necessario no momento como diretorios em si, pastas
def test_needsfiles(tmp_path):
    print(tmp_path)
    assert 0


Inclua o nome tmp_pathna assinatura da função de teste e pytesto sistema buscará e chamará uma fábrica de fixtures para criar o recurso antes de executar a chamada da função de teste. Antes da execução do teste, pytestcria um diretório temporário exclusivo para cada invocação de teste:
Explique o pytest abaixo:
$ pytest -q test_tmp_path.py
F                                                                    [100%]
================================= FAILURES =================================
_____________________________ test_needsfiles ______________________________

tmp_path = PosixPath('PYTEST_TMPDIR/test_needsfiles0')

    def test_needsfiles(tmp_path):
        print(tmp_path)
>       assert 0
E       assert 0

test_tmp_path.py:3: AssertionError
--------------------------- Captured stdout call ---------------------------
PYTEST_TMPDIR/test_needsfiles0
========================= short test summary info ==========================
FAILED test_tmp_path.py::test_needsfiles - assert 0
1 failed in 0.12s


Fixture:
Quando o pytest executa um teste, ele examina os parâmetro na assinatura da função de teste e procura por fixtures que tenham os mesmos nomes que esses parâmetros. Assim que o pytest encontra, ele executa essas fixtures, captura o que elas retornarem(se houver algo errado) e passa esses objetos para a função de teste como argumentos

Exemplo rápido 
import pytest


class Fruit:
    def __init__(self, name):
        self.name = name
        self.cubed = False

    def cube(self):
        self.cubed = True


class FruitSalad:
    def __init__(self, *fruit_bowl):
        self.fruit = fruit_bowl
        self._cube_fruit()

    def _cube_fruit(self):
        for fruit in self.fruit:
            fruit.cube()


# Arrange
@pytest.fixture
def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]


def test_fruit_salad(fruit_bowl):
    # Act
    fruit_salad = FruitSalad(*fruit_bowl)

    # Assert
    assert all(fruit.cubed for fruit in fruit_salad.fruit)

    Neste exemplo, test_fruit_salad“ requests ” fruit_bowl(ou seja, `requests` ), e quando o pytest vê isso, ele executará a função de teste e passará o objeto retornado como argumento.def test_fruit_salad(fruit_bowl):fruit_bowltest_fruit_saladfruit_bowl

Eis, em linhas gerais, o que aconteceria se fizéssemos isso manualmente:

def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]


def test_fruit_salad(fruit_bowl):
    # Act
    fruit_salad = FruitSalad(*fruit_bowl)

    # Assert
    assert all(fruit.cubed for fruit in fruit_salad.fruit)


# Arrange
bowl = fruit_bowl()
test_fruit_salad(fruit_bowl=bowl)

fixture requer others fixture:
Isso é benefico pois permite dividir requisitos complexos em funções mais simples e organizada. Exemplo (comente esse código da forma como estou acostumado)
# contents of test_append.py
import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order(first_entry):
    return [first_entry]


def test_string(order):
    # Act
    order.append("b")

    # Assert
    assert order == ["a", "b"]

Perceba, é o mesmo exemplo de antes com poucas alterações. Os fixtures no pytest SOLICITAM fixtures da mesma forma que os testes. Todas as mesmas regras de requisião se aplcam aos fixture que são solicitados para teste.
def first_entry():
    return "a"


def order(first_entry):
    return [first_entry]


def test_string(order):
    # Act
    order.append("b")

    # Assert
    assert order == ["a", "b"]


entry = first_entry()
the_list = order(first_entry=entry)
test_string(order=the_list)


Fixtures are reusable:
Isso é extremamente útil para garantir que os testes não sejam afetados uns pelos outros. Podemos usar esse sistema para garantir que cada teste receba seu próprio lote de dados novo e comece de um estado limpo, para que possa fornecer resultados consistentes e repetíveis.

# contents of test_append.py
import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order(first_entry):
    return [first_entry]


def test_string(order):
    # Act
    order.append("b")

    # Assert
    assert order == ["a", "b"]


def test_int(order):
    # Act
    order.append(2)

    # Assert
    assert order == ["a", 2]

Cada teste recebe sua própria copia desse list de objeto. Ou seja, o order fixture está executando duas vezes (o mesmo vale para o first_entry). Manualmente: 
def first_entry():
    return "a"


def order(first_entry):
    return [first_entry]


def test_string(order):
    # Act
    order.append("b")

    # Assert
    assert order == ["a", "b"]


def test_int(order):
    # Act
    order.append(2)

    # Assert
    assert order == ["a", 2]


entry = first_entry()
the_list = order(first_entry=entry)
test_string(order=the_list)

entry = first_entry()
the_list = order(first_entry=entry)
test_int(order=the_list)

Um teste/ajuste pode solicitar mais de um ajuste por vez
Os testes e as configurações não se limitam a solicitar uma única configuração por vez. Eles podem solicitar quantas quiserem. Aqui está outro exemplo rápido para demonstrar:

# contents of test_append.py
import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def second_entry():
    return 2


# Arrange
@pytest.fixture
def order(first_entry, second_entry):
    return [first_entry, second_entry]


# Arrange
@pytest.fixture
def expected_list():
    return ["a", 2, 3.0]


def test_string(order, expected_list):
    # Act
    order.append(3.0)

    # Assert
    assert order == expected_list

Os dados de teste podem ser solicitados mais de uma vez por teste (os valores de retorno são armazenados em cache)
As fixtures também podem ser solicitadas mais de uma vez durante o mesmo teste, e o pytest não as executará novamente para esse teste. Isso significa que podemos solicitar fixtures em várias fixtures que dependem delas (e até mesmo novamente no próprio teste) sem que essas fixtures sejam executadas mais de uma vez.
# contents of test_append.py
import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order():
    return []


# Act
@pytest.fixture
def append_first(order, first_entry):
    return order.append(first_entry)


def test_string_only(append_first, order, first_entry):
    # Assert
    assert order == [first_entry]

Se uma fixture solicitada fosse executada uma vez para cada vez que fosse solicitado durante um teste, o teste falharia porque tanto o teste append_first quanto o teste test_string_only veria o fixture order como uma lista vazia(ou seja, []). No entanto, como o valor de retorno de 'orderF foi armazenado em cache (juntamente com quaisquer efeitos colaterais em sua execuçãi pudesse ter tido). Após a primeira que vez for chamado, tanto o teste quanto o teste append_first estavam referenciando o mesmo objeto , e o teste viu o efeito append_first que f teve esse objeto

Autouse fixtures (fixtures you don’t have to request)
As vezes, você pode querer ter um fixture (ou até mesmo varios) do qual todos os seus testes dependerão. Os fixtures do "uso automatico" são uma maneira conveniente de fazer com que todos os testes os solicitem automaticamente. Isso pode eliminar muitas solicitações redundantes e até mesmo proporcionar um uso mais avançado dos fixture

import pytest


@pytest.fixture
def first_entry():
    return "a"


@pytest.fixture
def order(first_entry):
    return []


@pytest.fixture(autouse=True)
def append_first(order, first_entry):
    return order.append(first_entry)


def test_string_only(order, first_entry):
    assert order == [first_entry]


def test_string_and_int(order, first_entry):
    order.append(2)
    assert order == [first_entry, 2]

Neste exemplo, o append_firstfixture é um fixture de uso automático. Como ele ocorre automaticamente, ambos os testes são afetados por ele, mesmo que nenhum dos testes o tenha solicitado . Isso não significa que eles não possam ser solicitados ; apenas que não é necessário .

Eu não sei isso sobre conexão com servidor SMTP mas com a função scope="module" ao parametro pytest.fixture, podemos criar essa conexão.
Fazendo outras funçõe sde teste receberem essa conexão. Para que isso serviria e mais? se encaixaria na competição. traga código e sua avaliação no pytest de exemplo


Fixture scopes:
Criadas a primeira vez por um teste e são destruidas com base em seu scope

function = Escopo Padrão, o objeto de teste é destruido ao final do teste

Mostre de forma visual a diferenã de function e class:
class = O dispositivo foi destruído durante a desmontagem do último teste da turma
module = O dispositivo de teste é destruido durante desmonstagem do último teste da turma

package = O fixture é destrúido durante a finalização do último teste no pacote onde o fixture está definido, incluindo subpacotes e subdiretórios dentro dele
session = O dispositivo é destruído ao final da sessão de teste

Dynamic scope
Em certos casos, pode ser preciso alterar o escopo do fixture sem alterar o código. Na execução se passa uma função para scope, a função deve retornar uma string com um escopo válido e será executada uma única vez. 
Será chamada com dois argumentos nomeados: fixture_name e config

Isso pode ser especialmente útil ao lidar com recursos que precisam de tempo para configuração, como a criação de um contêiner Docker. Você pode usar o argumento de linha de comando para controlar o escopo dos contêineres criados para diferentes ambientes. Veja o exemplo abaixo.

def determine_scope(fixture_name, config):
    if config.getoption("--keep-containers", None):
        return "session"
    return "function"


@pytest.fixture(scope=determine_scope)
def docker_container():
    yield spawn_container()

(Será necessario essa parte)

Teardown/Cleanup
Para evitar que um teste interfirá em outro (e para não sobrecarregar o sistema com montanhas de dados) existe formas de realizar essa limpeza de duas formas:
yield fixtures = É um subtituto do return
Assim que o pytest determinar uma ordem linear para os fixtures, ele executará cada um até que retorne um valor ou produza um erro, e então passará para o próximo fixture na lista para fazer o mesmo.

Assim que o teste for concluído, o pytest percorrerá a lista de fixtures novamente, mas na ordem inversa , pegando cada uma que gerou um erro e executando o código dentro dela que estava após a yieldinstrução.

Como um exemplo simples, considere este módulo básico de e-mail:

# content of emaillib.py
class MailAdminClient:
    def create_user(self):
        return MailUser()

    def delete_user(self, user):
        # do some cleanup
        pass


class MailUser:
    def __init__(self):
        self.inbox = []

    def send_email(self, email, other):
        other.inbox.append(email)

    def clear_mailbox(self):
        self.inbox.clear()


class Email:
    def __init__(self, subject, body):
        self.subject = subject
        self.body = body
Digamos que queremos testar o envio de e-mail de um usuário para outro. Primeiro, precisamos criar cada usuário, depois enviar o e-mail de um usuário para o outro e, por fim, verificar se o outro usuário recebeu a mensagem em sua caixa de entrada. Se quisermos limpar os dados após a execução do teste, provavelmente precisaremos garantir que a caixa de entrada do outro usuário esteja vazia antes de excluí-lo; caso contrário, o sistema poderá apresentar erros.

Eis um exemplo de como isso poderia ser:

# content of test_emaillib.py
from emaillib import Email, MailAdminClient

import pytest


@pytest.fixture
def mail_admin():
    return MailAdminClient()


@pytest.fixture
def sending_user(mail_admin):
    user = mail_admin.create_user()
    yield user
    mail_admin.delete_user(user)


@pytest.fixture
def receiving_user(mail_admin):
    user = mail_admin.create_user()
    yield user
    user.clear_mailbox()
    mail_admin.delete_user(user)


def test_email_received(sending_user, receiving_user):
    email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(email, receiving_user)
    assert email in receiving_user.inbox
Por receiving_userser o último dispositivo a ser executado durante a montagem, ele é o primeiro a ser executado durante a desmontagem.

Existe o risco de que, mesmo com a ordem correta no que diz respeito à desmontagem, isso não garanta uma limpeza segura. Esse assunto é abordado com mais detalhes em Desmontagens seguras .

$ pytest -q test_emaillib.py
.                                                                    [100%]
1 passed in 0.12s

Já sabendo yield seria necessario aprender isso? Adicionando finalizadores diretamente. Se sim busque me explicar o que é, seu funcionamento e código aqui: https://docs.pytest.org/en/stable/how-to/fixtures.html


Safe teardowns:
Um erro pode deixar vestigios dos nossos testes, o que pode causar problemas adicionais rapidamente. Exemplo:
# content of test_emaillib.py
from emaillib import Email, MailAdminClient

import pytest


@pytest.fixture
def setup():
    mail_admin = MailAdminClient()
    sending_user = mail_admin.create_user()
    receiving_user = mail_admin.create_user()
    email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(email, receiving_user)
    yield receiving_user, email
    receiving_user.clear_mailbox()
    mail_admin.delete_user(sending_user)
    mail_admin.delete_user(receiving_user)


def test_email_received(setup):
    receiving_user, email = setup
    assert email in receiving_user.inbox

Esta versão é muito mais compacta, mas também é mais difícil de ler, não tem nomes descritivos para os equipamentos e nenhum deles pode ser reutilizado facilmente.

Existe também um problema mais sério: se alguma dessas etapas de configuração gerar uma exceção, nenhum código de desmontagem será executado.

Uma opção seria usar esse addfinalizermétodo em vez de fixtures de yield, mas isso poderia se tornar bastante complexo e difícil de manter (e não seria mais compacto).



Safe fixture structure
A montagem de uma estrutura segura exige cada fixture seja limitada a apenas uma ação de mudança de estado, agrupadas em seu código de finalização. A propabilidade de uma operação de alteração de estado falhar, mas ainda assim modificar o estado é insignificante visto que a maioria dessas operações tende a ser baseada em transações. Portanto se garantir que qualquer ação bem-sucedida de alteração de estado seja desfeita, movendo-a para uma função de teste separada e isolado-a de outras ações de alteração de estado que possam falhar, nossos testes terão a melhor chance de deixar o ambiente de teste da mesma forma que o encontram

Consegue deixar esse passo a passo mais visual? seja gerando imagem ou tirando print do funcionamento?:
Crie um usuário através dessa API administrativa.
Inicie um navegador usando o Selenium.
Acesse a página de login do nosso site.
Faça login com a conta do usuário que criamos.
Afirme que o nome deles está no cabeçalho da página de destino.

Não é de bom tom deixar esse usuário no sistema, nem essa sessão do navegador em execução, então precisamos garantir que os recursos que os recursos que criam esse elementos façam a limpeza necessária após o uso.
Exemplo:
Neste exemplo, presume-se que certas fixtures (ou seja, base_urle admin_credentials) existam em outro lugar. Portanto, por enquanto, vamos assumir que elas existem e simplesmente não as estamos analisando.

from uuid import uuid4
from urllib.parse import urljoin

from selenium.webdriver import Chrome
import pytest

from src.utils.pages import LoginPage, LandingPage
from src.utils import AdminApiClient
from src.utils.data_types import User


@pytest.fixture
def admin_client(base_url, admin_credentials):
    return AdminApiClient(base_url, **admin_credentials)


@pytest.fixture
def user(admin_client):
    _user = User(name="Susan", username=f"testuser-{uuid4()}", password="P4$$word")
    admin_client.create_user(_user)
    yield _user
    admin_client.delete_user(_user)


@pytest.fixture
def driver():
    _driver = Chrome()
    yield _driver
    _driver.quit()


@pytest.fixture
def login(driver, base_url, user):
    driver.get(urljoin(base_url, "/login"))
    page = LoginPage(driver)
    page.login(user)


@pytest.fixture
def landing_page(driver, login):
    return LandingPage(driver)


def test_name_on_landing_page_after_login(landing_page, user):
    assert landing_page.header == f"Welcome, {user.name}!"
A forma como as dependências estão dispostas torna incerto se um user teste seria executado antes do driveroutro. Mas isso não é um problema, pois são operações atômicas e, portanto, não importa qual seja executada primeiro, já que a sequência de eventos para o teste ainda é linearizável . O que importa é que, independentemente de qual seja executada primeiro, se um deles gerar uma exceção enquanto o outro não geraria, nenhum deixará rastros. Se driver o primeiro teste for executado antes do segundo usere usergerar uma exceção, o driver ainda será encerrado e o usuário nunca terá sido criado. E se drivero primeiro teste fosse o que gerasse a exceção, o driver nunca teria sido iniciado e o usuário nunca teria sido criado.

Running multiple assert statements safely
Quando você quiser executar varias verificações (asserts) após toda essa configuração. O pytest oferece uma maneira
Amplie o escopo -> defina a etapa da ação como recurso de uso automático -> garanta que todos os recursos estejam direcionados a esse escopo de nível superior

Fixtures can introspect the requesting test context
Fixtures podem receber o request objeto para introséctar o contexto da função, classe ou modulo de teste. "requisitante". Expandindo ainda mais o smtp_connection. Exemplo de fixture anterior: Ler a URL do servidor opcional do modulo de teste que utiliza nossa fixture
# content of conftest.py
import smtplib

import pytest


@pytest.fixture(scope="module")
def smtp_connection(request):
    server = getattr(request.module, "smtpserver", "smtp.gmail.com")
    smtp_connection = smtplib.SMTP(server, 587, timeout=5)
    yield smtp_connection
    print(f"finalizing {smtp_connection} ({server})")
    smtp_connection.close()

Usamos o request.moduleatributo para obter opcionalmente um smtpserveratributo do módulo de teste. Se executarmos novamente, pouca coisa terá mudado:

$ pytest -s -q --tb=no test_module.py
FFfinalizing <smtplib.SMTP object at 0xdeadbeef0002> (smtp.gmail.com)

========================= short test summary info ==========================
FAILED test_module.py::test_ehlo - assert 0
FAILED test_module.py::test_noop - assert 0
2 failed in 0.12s
Vamos criar rapidamente outro módulo de teste que defina o URL do servidor em seu namespace:

# content of test_anothersmtp.py

smtpserver = "mail.python.org"  # will be read by smtp fixture


def test_showhelo(smtp_connection):
    assert 0, smtp_connection.helo()
Executando-o:

$ pytest -qq --tb=short test_anothersmtp.py
F                                                                    [100%]
================================= FAILURES =================================
______________________________ test_showhelo _______________________________
test_anothersmtp.py:6: in test_showhelo
    assert 0, smtp_connection.helo()
E   AssertionError: (250, b'mail.python.org')
E   assert 0
------------------------- Captured stdout teardown -------------------------
finalizing <smtplib.SMTP object at 0xdeadbeef0003> (mail.python.org)
========================= short test summary info ==========================
FAILED test_anothersmtp.py::test_showhelo - AssertionError: (250, b'mail....
Voilà! A smtp_connectionfunção fixture identificou o nome do nosso servidor de e-mail no namespace do módulo.

Using markers to pass data to fixtures
Utilizando o request objeto, um fixture também pode acessar marcadores que são aplicados a uma função de teste. Isso pode ser últil para passar dados de um teste para um fixture
import pytest


@pytest.fixture
def fixt(request):
    marker = request.node.get_closest_marker("fixt_data")
    if marker is None:
        # Handle missing marker in some way...
        data = None
    else:
        data = marker.args[0]

    # Do something with the data
    return data


@pytest.mark.fixt_data(42)
def test_fixt(fixt):
    assert fixt == 42


Factories as fixtures
O padrão "fábrica como fixture" pode ser útil em situações onde o resultado de uma fixture é necessário várias vezes em um único teste. Em vez de retornar os dados diretamente, a fixture retorna uma função que gera os dados. Essa função pode então ser chamada várias vezes no teste.

As fábricas podem ter parâmetros conforme necessário:

@pytest.fixture
def make_customer_record():
    def _make_customer_record(name):
        return {"name": name, "orders": []}

    return _make_customer_record


def test_customer_records(make_customer_record):
    customer_1 = make_customer_record("Lisa")
    customer_2 = make_customer_record("Mike")
    customer_3 = make_customer_record("Meredith")
Se os dados criados pela fábrica precisarem ser gerenciados, o dispositivo pode cuidar disso:

@pytest.fixture
def make_customer_record():
    created_records = []

    def _make_customer_record(name):
        record = models.Customer(name=name, orders=[])
        created_records.append(record)
        return record

    yield _make_customer_record

    for record in created_records:
        record.destroy()


def test_customer_records(make_customer_record):
    customer_1 = make_customer_record("Lisa")
    customer_2 = make_customer_record("Mike")
    customer_3 = make_customer_record("Meredith")

Parametrizing fixtures
Podem receber parametrize (dia03) caso sejam chamadas varias vezes, executando cada vez o conjunto dependentes,ou seja, os testes que dependem dessa função de teste. Podemos sinalizar o fixture para crias duas smtp_connection instanciadas, o que fará com que todos os testes utilizando fixture seja executado duas vezes. A função do fixture é acessa cada paramertro por meio do request objeto especial
# content of conftest.py
import smtplib

import pytest


@pytest.fixture(scope="module", params=["smtp.gmail.com", "mail.python.org"])
def smtp_connection(request):
    smtp_connection = smtplib.SMTP(request.param, 587, timeout=5)
    yield smtp_connection
    print(f"finalizing {smtp_connection}")
    smtp_connection.close()
A principal mudança é a declaração de params`with` @pytest.fixture, uma lista de valores para cada um dos quais a função de teste executará e poderá acessar um valor através de ` request.param. Nenhum código da função de teste precisa ser alterado. Então, vamos executar novamente:

$ pytest -q test_module.py
FFFF                                                                 [100%]
================================= FAILURES =================================
________________________ test_ehlo[smtp.gmail.com] _________________________

smtp_connection = <smtplib.SMTP object at 0xdeadbeef0004>

    def test_ehlo(smtp_connection):
        response, msg = smtp_connection.ehlo()
        assert response == 250
        assert b"smtp.gmail.com" in msg
>       assert 0  # for demo purposes
        ^^^^^^^^
E       assert 0

test_module.py:7: AssertionError
________________________ test_noop[smtp.gmail.com] _________________________

smtp_connection = <smtplib.SMTP object at 0xdeadbeef0004>

    def test_noop(smtp_connection):
        response, msg = smtp_connection.noop()
        assert response == 250
>       assert 0  # for demo purposes
        ^^^^^^^^
E       assert 0

test_module.py:13: AssertionError
________________________ test_ehlo[mail.python.org] ________________________

smtp_connection = <smtplib.SMTP object at 0xdeadbeef0005>

    def test_ehlo(smtp_connection):
        response, msg = smtp_connection.ehlo()
        assert response == 250
>       assert b"smtp.gmail.com" in msg
E       AssertionError: assert b'smtp.gmail.com' in b'mail.python.org\nPIPELINING\nSIZE 51200000\nETRN\nSTARTTLS\nAUTH DIGEST-MD5 NTLM CRAM-MD5\nENHANCEDSTATUSCODES\n8BITMIME\nDSN\nSMTPUTF8\nCHUNKING'

test_module.py:6: AssertionError
-------------------------- Captured stdout setup ---------------------------
finalizing <smtplib.SMTP object at 0xdeadbeef0004>
________________________ test_noop[mail.python.org] ________________________

smtp_connection = <smtplib.SMTP object at 0xdeadbeef0005>

    def test_noop(smtp_connection):
        response, msg = smtp_connection.noop()
        assert response == 250
>       assert 0  # for demo purposes
        ^^^^^^^^
E       assert 0

test_module.py:13: AssertionError
------------------------- Captured stdout teardown -------------------------
finalizing <smtplib.SMTP object at 0xdeadbeef0005>
========================= short test summary info ==========================
FAILED test_module.py::test_ehlo[smtp.gmail.com] - assert 0
FAILED test_module.py::test_noop[smtp.gmail.com] - assert 0
FAILED test_module.py::test_ehlo[mail.python.org] - AssertionError: asser...
FAILED test_module.py::test_noop[mail.python.org] - assert 0
4 failed in 0.12s

Observamos que nossas duas funções de teste foram executadas duas vezes cada, em smtp_connectioninstâncias diferentes. Note também que, com a mail.python.org conexão, o segundo teste falha test_ehloporque uma string de servidor diferente da recebida era esperada.

O pytest irá gerar uma string que representa o ID do teste para cada valor de fixture em uma fixture parametrizada, como test_ehlo[smtp.gmail.com]nos test_ehlo[mail.python.org]exemplos acima. Esses IDs podem ser usados -k​​para selecionar casos específicos a serem executados e também identificarão o caso específico quando um deles falhar. Executar o pytest com `pytest -i` --collect-onlyexibirá os IDs gerados.

Números, strings e booleanos Noneterão sua representação usual em string usada no ID do teste. Para outros objetos, o pytest criará uma string com base no nome do argumento. É possível personalizar a string usada no ID do teste para um determinado valor de fixture usando o idsargumento de palavra-chave:

# content of test_ids.py
import pytest


@pytest.fixture(params=[0, 1], ids=["spam", "ham"])
def a(request):
    return request.param


def test_a(a):
    pass


def idfn(fixture_value):
    if fixture_value == 0:
        return "eggs"
    else:
        return None


@pytest.fixture(params=[0, 1], ids=idfn)
def b(request):
    return request.param


def test_b(b):
    pass
O exemplo acima mostra como ` idsis` pode ser tanto uma lista de strings a serem usadas quanto uma função que será chamada com o valor do fixture e, em seguida, deverá retornar uma string para uso. No último caso, se a função retornar ` Nonenull`, o ID gerado automaticamente pelo pytest será usado.

A execução dos testes acima resulta na utilização dos seguintes IDs de teste:

$ pytest --collect-only
=========================== test session starts ============================
platform linux -- Python 3.x.y, pytest-9.x.y, pluggy-1.x.y
rootdir: /home/sweet/project
collected 12 items

<Dir fixtures.rst-237>
  <Module test_anothersmtp.py>
    <Function test_showhelo[smtp.gmail.com]>
    <Function test_showhelo[mail.python.org]>
  <Module test_emaillib.py>
    <Function test_email_received>
  <Module test_finalizers.py>
    <Function test_bar>
  <Module test_ids.py>
    <Function test_a[spam]>
    <Function test_a[ham]>
    <Function test_b[eggs]>
    <Function test_b[1]>
  <Module test_module.py>
    <Function test_ehlo[smtp.gmail.com]>
    <Function test_noop[smtp.gmail.com]>
    <Function test_ehlo[mail.python.org]>
    <Function test_noop[mail.python.org]>

======================= 12 tests collected in 0.12s ========================

Using marks with parametrized fixtures
pytest.param() é usado para aplicar marcas em conjuntos de valores de fixtures parametrizadas da mesma forma que podem ser usadas com @pytest.mark.parametrize
Exemplo:

# content of test_fixture_marks.py
import pytest


@pytest.fixture(params=[0, 1, pytest.param(2, marks=pytest.mark.skip)])
def data_set(request):
    return request.param


def test_data(data_set):
    pass
Executar este teste irá ignorar a invocação de data_setcom o valor 2:

$ pytest test_fixture_marks.py -v
=========================== test session starts ============================
platform linux -- Python 3.x.y, pytest-9.x.y, pluggy-1.x.y -- $PYTHON_PREFIX/bin/python
cachedir: .pytest_cache
rootdir: /home/sweet/project
collecting ... collected 3 items

test_fixture_marks.py::test_data[0] PASSED                           [ 33%]
test_fixture_marks.py::test_data[1] PASSED                           [ 66%]
test_fixture_marks.py::test_data[2] SKIPPED (unconditional skip)     [100%]

======================= 2 passed, 1 skipped in 0.12s =======================


Modularity: using fixtures from a fixture function
as funções de fixture podem usar outras fixtures. Isso contribui para um design modular das suas fixtures e permite a reutilização de fixtures específicas do framework em diversos projetos.

Automatic grouping of tests by fixture instances
# content of test_appsetup.py

import pytest


class App:
    def __init__(self, smtp_connection):
        self.smtp_connection = smtp_connection


@pytest.fixture(scope="module")
def app(smtp_connection):
    return App(smtp_connection)


def test_smtp_connection_exists(app):
    assert app.smtp_connection
Aqui declaramos uma appfunção que recebe a smtp_connectionfunção previamente definida e instancia um Appobjeto com ela. Vamos executá-la:

$ pytest -v test_appsetup.py
=========================== test session starts ============================
platform linux -- Python 3.x.y, pytest-9.x.y, pluggy-1.x.y -- $PYTHON_PREFIX/bin/python
cachedir: .pytest_cache
rootdir: /home/sweet/project
collecting ... collected 2 items

test_appsetup.py::test_smtp_connection_exists[smtp.gmail.com] PASSED [ 50%]
test_appsetup.py::test_smtp_connection_exists[mail.python.org] PASSED [100%]

============================ 2 passed in 0.12s =============================
Devido à parametrização de smtp_connection, o teste será executado duas vezes com duas Appinstâncias diferentes e respectivos servidores SMTP. Não é necessário que o appfixture esteja ciente da smtp_connection parametrização, pois o pytest analisará completamente o grafo de dependências do fixture.

Note que o appfixture tem um escopo modulee usa um fixture com escopo de módulo smtp_connection. O exemplo ainda funcionaria se smtp_connectionestivesse em cache em um sessionescopo: é aceitável que fixtures usem fixtures com escopo "mais amplo", mas não o contrário: um fixture com escopo de sessão não poderia usar um com escopo de módulo de forma significativa.


ACho que não compreendi tão bem Use fixtures in classes and modules with e Automatic grouping of tests by fixture instances
Use fixtures in classes and modules with usefixtures
Às vezes, as funções de teste não precisam acessar diretamente um objeto de fixture. Por exemplo, os testes podem exigir que operem com um diretório vazio como diretório de trabalho atual, mas, fora isso, não se importam com o diretório concreto. Veja como você pode usar as tempfile fixtures padrão do pytest para conseguir isso. Separamos a criação da fixture em um conftest.py arquivo:

# content of conftest.py

import os
import tempfile

import pytest


@pytest.fixture
def cleandir():
    with tempfile.TemporaryDirectory() as newpath:
        old_cwd = os.getcwd()
        os.chdir(newpath)
        yield
        os.chdir(old_cwd)
e declare seu uso em um módulo de teste por meio de um usefixturesmarcador:

# content of test_setenv.py
import os

import pytest


@pytest.mark.usefixtures("cleandir")
class TestDirectoryInit:
    def test_cwd_starts_empty(self):
        assert os.listdir(os.getcwd()) == []
        with open("myfile", "w", encoding="utf-8") as f:
            f.write("hello")

    def test_cwd_again_starts_empty(self):
        assert os.listdir(os.getcwd()) == []
Devido ao usefixturesmarcador, o cleandirfixture será necessário para a execução de cada método de teste, assim como se você tivesse especificado um argumento de função "cleandir" para cada um deles. Vamos executá-lo para verificar se nosso fixture está ativado e se os testes são aprovados:

$ pytest -q
..                                                                   [100%]
2 passed in 0.12s
Você pode especificar vários dispositivos de fixação desta forma:

@pytest.mark.usefixtures("cleandir", "anotherfixture")
def test(): ...
e você pode especificar o uso de fixtures no nível do módulo de teste usando pytestmark:

pytestmark = pytest.mark.usefixtures("cleandir")
Também é possível incluir os parâmetros necessários para todos os testes do seu projeto em um arquivo de configuração:

# content of pytest.toml
[pytest]
usefixtures = ["cleandir"]
Aviso

@pytest.mark.usefixturesNão pode ser usado em funções de fixação . Por exemplo, isto é um erro:

@pytest.mark.usefixtures("my_other_fixture")
@pytest.fixture
def my_fixture_that_sadly_wont_use_my_other_fixture(): ...

diretórios e arquivos temporários em testes - Tutorial:

O tmp_path fixture
Você pode usar o tmp_path recurso de configuração que fornecerá um diretório temporário exclusivo para cada função de teste

tmp_pathé um pathlib.Pathobjeto. Aqui está um exemplo de uso de teste:

# content of test_tmp_path.py
CONTENT = "content"


def test_create_file(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "hello.txt"
    p.write_text(CONTENT, encoding="utf-8")
    assert p.read_text(encoding="utf-8") == CONTENT
    assert len(list(tmp_path.iterdir())) == 1
    assert 0

Executar este código resultaria em um teste aprovado, exceto pela última linha, que usamos para analisar os valores:assert 0

Explique a analise do pytest:
$ pytest test_tmp_path.py
=========================== test session starts ============================
platform linux -- Python 3.x.y, pytest-9.x.y, pluggy-1.x.y
rootdir: /home/sweet/project
collected 1 item

test_tmp_path.py F                                                   [100%]

================================= FAILURES =================================
_____________________________ test_create_file _____________________________

tmp_path = PosixPath('PYTEST_TMPDIR/test_create_file0')

    def test_create_file(tmp_path):
        d = tmp_path / "sub"
        d.mkdir()
        p = d / "hello.txt"
        p.write_text(CONTENT, encoding="utf-8")
        assert p.read_text(encoding="utf-8") == CONTENT
        assert len(list(tmp_path.iterdir())) == 1
>       assert 0
E       assert 0

test_tmp_path.py:11: AssertionError
========================= short test summary info ==========================
FAILED test_tmp_path.py::test_create_file - assert 0
============================ 1 failed in 0.12s =============================

Por padrão, pytest o diretório tempórario é mantido pelas últimas 3 pytest invocados. Invocações smultâneas da mesma função de teste são suportadas e configurando o diretório temporia base para ser o único em cada execução simultanea

Trata- tmp_path_factoryse de um recurso com escopo de sessão que pode ser usado para criar diretórios temporários arbitrários a partir de qualquer outro recurso ou teste.

Por exemplo, suponha que seu conjunto de testes precise de uma imagem grande em disco, gerada proceduralmente. Em vez de calcular a mesma imagem para cada teste que a utiliza tmp_path, você pode gerá-la uma única vez por sessão para economizar tempo:

# contents of conftest.py
import pytest


@pytest.fixture(scope="session")
def image_file(tmp_path_factory):
    img = compute_expensive_image()
    fn = tmp_path_factory.mktemp("data") / "img.png"
    img.save(fn)
    return fn


# contents of test_image.py
def test_histogram(image_file):
    img = load_image(image_file)
    # compute and test histogram
Dúvida? eu consigo simular de tudo? imagens, videos, exe, qualquer tipo de mock em tamanho pode ser feito por aqui e será armanezado temporariamente



IMPORTANTE: Os acessórios tmpdire tmpdir_factoryequipamentos 
Os fixtures tmpdir`and` tmpdir_factorysão semelhantes a tmp_path `and` tmp_path_factory, mas usam/retornam objetos `py.path.local` legados em vez de pathlib.Pathobjetos padrão.

Os diretórios temporários, retornados pelos fixtures tmp_path`and` (agora obsoletos) tmpdir, são criados automaticamente em um diretório temporário base, em uma estrutura que depende da --basetempopção:

Por padrão (quando a --basetempopção não está definida), os diretórios temporários seguirão este modelo:

{temproot}/pytest-of-{user}/pytest-{num}/{testname}/
onde:

{temproot}é o diretório temporário do sistema, conforme determinado por tempfile.gettempdir(). Ele pode ser substituído por .PYTEST_DEBUG_TEMPROOTvariável de ambiente

{user}é o nome de usuário que está executando os testes,

{num}é um número que é incrementado a cada execução do conjunto de testes.

{testname}é uma versão higienizada de .the name of the current test

O marcador de posição com incremento automático {num}fornece um recurso básico de retenção e evita que os resultados existentes de execuções de teste anteriores sejam removidos indiscriminadamente. Por padrão, os últimos 3 diretórios temporários são mantidos, mas esse comportamento pode ser configurado com tmp_path_retention_counte tmp_path_retention_policy.

Quando a --basetempopção é usada (por exemplo, ), ela será usada diretamente como diretório temporário base:pytest --basetemp=mydir

{basetemp}/{testname}/
Note que, neste caso, não há recurso de retenção: apenas os resultados da execução mais recente serão mantidos.