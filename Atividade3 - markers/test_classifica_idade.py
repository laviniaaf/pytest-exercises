import pytest
from classifica_idade import classifica_idade


@pytest.mark.parametrize("idade, classificacao", [(25, "adulto"), (34, "adulto")])
def test_calcula_idade(idade, classificacao):
	assert classifica_idade(idade) == classificacao

@pytest.mark.crianca
def test_classifica_idade_crianca():
    assert classifica_idade(10) == "criança"

@pytest.mark.adolescente
def test_classifica_idade_adolescente():
    assert classifica_idade(15) == "adolescente"
    assert classifica_idade(19) == "adolescente"

@pytest.mark.idoso
def test_classifica_idade_idoso():
    assert classifica_idade(60) == "idoso"
    assert classifica_idade(85) == "idoso"