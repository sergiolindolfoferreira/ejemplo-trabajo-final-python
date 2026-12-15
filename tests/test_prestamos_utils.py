import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prestamos_utils import (  # noqa: E402
    calcular_cuota,
    calcular_intereses_totales,
    clasificar_esfuerzo,
)


def test_cuota_sistema_frances():
    assert round(calcular_cuota(180000, 3.25, 25), 4) == 877.1692


def test_cuota_sin_intereses():
    assert calcular_cuota(12000, 0, 4) == 250


def test_cuota_con_entradas_no_validas():
    with pytest.raises(ValueError):
        calcular_cuota(0, 3, 10)
    with pytest.raises(ValueError):
        calcular_cuota(1000, 3, 0)
    with pytest.raises(ValueError):
        calcular_cuota(1000, -1, 5)


def test_intereses_totales_son_cuotas_menos_capital():
    cuota = calcular_cuota(180000, 3.25, 25)
    assert calcular_intereses_totales(180000, 3.25, 25) == pytest.approx(cuota * 300 - 180000)
    assert calcular_intereses_totales(12000, 0, 4) == 0


@pytest.mark.parametrize(
    "cuota, esperado",
    [(599.99, "Bajo"), (600, "Medio"), (800, "Medio"), (800.01, "Alto")],
)
def test_clasificar_esfuerzo_en_los_limites(cuota, esperado):
    assert clasificar_esfuerzo(cuota, 2000) == esperado


def test_clasificar_esfuerzo_sin_ingresos():
    with pytest.raises(ValueError):
        clasificar_esfuerzo(500, 0)
