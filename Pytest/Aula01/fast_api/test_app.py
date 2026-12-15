from http import HTTPStatus
from fast_api.app import app
from tast_api.testclient import TestClient

def test_root_deve_retornar_ola_mundo():
    #Esse teste tem 3 etapas (AAA)
    #A: Arrange - Aranjo (o que preciamos antes)
    #A: Act - Aciona - executa
    #A: Assert - Garanta que algo é algo - A é A
    
    #arrange
    client= TestClient(app)
    
    #act
    response = client.get('/')
    #assert
    assert response.json() == {'message': 'Olá mundo!'}