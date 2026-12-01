import numpy as np
import pandas as pd
import pytest

from src import metricas as met
from src.senal import posicion


def test_drawdown_con_retornos_conocidos():
    # Capital: 1.10 y luego 0.99, es decir, 10% por debajo del máximo
    retornos = pd.Series(np.log([1.10, 0.90]))

    curva = met.curva_drawdown(retornos)

    assert curva["capital"].tolist() == pytest.approx([1.10, 0.99])
    assert met.drawdown_maximo(retornos) == pytest.approx(-0.10)


def test_drawdown_cuenta_perdida_desde_capital_inicial():
    retornos = pd.Series(np.log([0.80, 1.00]))

    assert met.drawdown_maximo(retornos) == pytest.approx(-0.20)


@pytest.mark.parametrize("valor", [0.0, 0.01])
def test_sharpe_con_volatilidad_cero(valor):
    retornos = pd.Series([valor] * 100)

    assert met.sharpe(retornos) == 0


def test_posicion_no_usa_precios_futuros():
    precios = pd.Series(
        np.arange(100.0, 130.0),
        index=pd.date_range("2020-01-01", periods=30, freq="B"),
    )
    k = 20
    alterados = precios.copy()
    alterados.iloc[k] = 1.0  # desplome en el día k

    original = posicion(precios, 3, 5)
    nueva = posicion(alterados, 3, 5)

    # La posición del día k solo puede usar precios hasta k-1
    pd.testing.assert_series_equal(original.iloc[: k + 1], nueva.iloc[: k + 1])
    # Control: el cambio sí afecta después; si no, la prueba no probaría nada
    assert not original.iloc[k + 1 :].equals(nueva.iloc[k + 1 :])
