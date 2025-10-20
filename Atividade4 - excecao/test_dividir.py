import pytest
import logging
from dividir import dividir

logging.basicConfig(level=logging.INFO)

@pytest.mark.parametrize("numero, divisor, resultado_esperado", [(50, 10, 5), (20, 4, 5), (180, 2, 90)])
def test_dividir_numeros_positivos(numero, divisor, resultado_esperado):
    logging.info(f"Dividindo {numero} por {divisor} é igual a {resultado_esperado}...")
    assert dividir(numero, divisor) == resultado_esperado

@pytest.mark.parametrize("numero, divisor", [(10,0), (45, 0)])
def test_dividir_numero_por_zero(numero, divisor):
	with pytest.raises(ValueError) as excinfo:
		dividir(numero, divisor)
		assert "O divisor não pode ser zero." in str(excinfo.value)

def test_divisao_normal():
    assert dividir(90, 2) == 45