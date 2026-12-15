01 - Configurando o Ambiente de Desenvolvimento
#
Questão 1
Qual a função do pipx?


Instalar bibliotecas isoladamente de forma global
Uma alternativa ao venv
Uma alternativa ao pip
Criar e gerenciar ambientes virtuais para bibliotecas

#
Questão 2
Qual a função do Poetry?


Gerenciar um projeto python
Uma alternativa ao pip
Tem o mesmo propósito do pipx
Enviar
#
Questão 3
O que faz o comando fastapi dev?


Instala o FastAPI
Cria um ambiente de desenvolvimento para o FastAPI
Inicia o Uvicorn em modo de desenvolvimento
Inicia o servidor de produção do FastAPI
Enviar
#
Questão 4
Ao que se refere o endereço 127.0.0.1?


Ao endereço de rede local
Caminho de loopback
Endereço do FastAPI
Enviar
#
Questão 5
A flag do poetry --group dev instala os pacotes


de produção
de desenvolvimento
de testes
Enviar
#
Questão 6
Qual a função do poe (Poe the Poet) no nosso projeto?


Facilitar o manuseio das operações de terminal
Criar "atalhos" para comandos mais simples
Instalar ferramentas de desenvolvimento
Gerenciar o ambiente virtual
Enviar
#
Questão 7
O pytest é:


um formatador de código
um linter
framework de testes
Enviar
#
Questão 8
Qual a ordem esperada de execução de um teste?


act, assert, arrange
arrange, assert, act
arrange, act, assert
Enviar
#
Questão 9
Dentro do nosso teste, qual a função da chamada na linha em destaque?


def test_root_deve_retornar_ok_e_ola_mundo():
    client = TestClient(app)

    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá Mundo!'}

arrange
assert
act
Enviar
#
Questão 10
Na cobertura de testes, o que quer dizer Stmts?


Linhas não cobertas pelo teste
Linha cobertas pelo teste
Linhas de código
Enviar