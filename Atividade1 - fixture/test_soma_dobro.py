import pytest
from soma_dobro import soma_dobro 

@pytest.fixture # o fixture aqui cria uma lista de números que pode ser reutilizada em vários testes
def numero():
	return [1, 3, 5, 10, 13, 15]

@ pytest.fixture
def lista_com_numeros_negativos():
	return [-6, -7,-9]

def test_soma_dobro(numero):
	assert soma_dobro(numero) == 94
	
def test_soma_dobro_lista_vazia():
	assert soma_dobro([]) == 0

def test_soma_dobro_numeros_negativos(lista_com_numeros_negativos):
	assert soma_dobro(lista_com_numeros_negativos) == -44