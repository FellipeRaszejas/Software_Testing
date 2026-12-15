# Estou importando o fastAPI
from fastapi import FastAPI
# Passando para uma variavel o fastAPI

app = FastAPI()


@app.get('/')
def read_root():
    return {'message': 'Hello World'}
