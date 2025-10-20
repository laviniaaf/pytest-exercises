import pytest
from fatorial import fatorial

@pytest.mark.parametrize(
	"n", [0, 1]
)
def test_fatorial_zero_e_um(n):
	assert fatorial(n) == 1, f"O fatorial de {n} deve ser 1"

@pytest.mark.parametrize(
	"n, resultado_esperado", [
		(2, 2),
		(3, 6)
	]
)
def test_fatorial_outros_numeros(n, resultado_esperado):
    assert fatorial(n) == resultado_esperado, f"O fatorial de {n} deve ser {resultado_esperado}"

@pytest.mark.parametrize("entrada_negativa", [-4, -2])
def test_fatorial_numero_negativo(entrada_negativa):
    with pytest.raises(RecursionError):
        fatorial(entrada_negativa)