# Backtest de cruce de medias móviles

**Pregunta:** ¿un cruce de medias móviles supera a buy & hold, después de costos y evaluado fuera de muestra?

**Respuesta corta:** en los dos activos evaluados (SPY y ^MXX), no. El Sharpe de la estrategia en prueba fue menor que el de buy & hold. No se comprobó si esa diferencia es estadísticamente significativa.

## Cómo correrlo

```bash
python -m venv .venv
.venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

Después, ejecutar los notebooks desde `notebooks/`:

- `05_validacion.ipynb`: resultados de SPY.
- `07_graficas.ipynb`: gráficas de SPY.
- `08_acciones.ipynb`: ^MXX. Sobrescribe las imágenes con los mismos nombres.

## Metodología

- **Datos:** cierres diarios ajustados desde 2010, descargados con yfinance (hasta noviembre de 2026).
- **Señal:** invertido (1) si la media corta supera a la larga; fuera (0) en otro caso. La posición se desplaza un día para evitar sesgo de anticipación.
- **Retornos:** logarítmicos.
- **Costos:** 0.1% por cada cambio de posición. A buy & hold no se le cobra la compra inicial.
- **Partición:** primer 70% para entrenamiento y último 30% para prueba, en orden cronológico.
- **Selección:** ventana corta de 5 a 60 (de 5 en 5) y larga de 50 a 250 (de 10 en 10), con corta < larga: 248 combinaciones. Se elige el mayor Sharpe en entrenamiento, midiendo todas desde la misma fecha. Cada activo tiene su propia selección.
- **Sharpe:** `(exp(media diaria × 252) − 1) / (desviación diaria × √252)`, con tasa libre de riesgo 0.
- **Incertidumbre:** bootstrap de 2,000 remuestras sobre los retornos de prueba de la estrategia; intervalo percentil del 95%. Semillas: 34 (SPY) y 23 (^MXX).

## Resultados

| Activo | Ventanas | Sharpe entrenamiento | Sharpe prueba | Sharpe buy & hold (prueba) | IC 95% estrategia (prueba) |
|---|---|---|---|---|---|
| SPY | 5 / 190 | 1.00 | 0.44 | 0.63 | [−0.46, 1.44] |
| ^MXX | 40 / 50 | 0.17 | −0.26 | 0.38 | [−1.06, 0.64] |

## Gráficas (SPY)

Capital en el periodo de prueba:

![Capital](imagenes/Graficas%20de%20capital.png)

Drawdown en el periodo de prueba:

![Drawdown](imagenes/Graficas%20Drawdown.png)

Sharpe por combinación de ventanas en entrenamiento:

![Mapa de calor](imagenes/Mapa%20de%20calor%20Sharpe.png)

## Conclusión

- En ambos activos el Sharpe cae del entrenamiento a la prueba. Es compatible con sobreajuste, pero no lo demuestra: el mercado también pudo cambiar.
- En prueba, la estrategia quedó por debajo de buy & hold en Sharpe.
- Los dos intervalos incluyen cero: no hay evidencia suficiente de un Sharpe positivo.
- En SPY, la combinación ganadora está en el borde de la cuadrícula (corta = 5).

Estos resultados no permiten afirmar que la estrategia tenga ventaja, ni que buy & hold sea significativamente mejor.

## Limitaciones

- Sin slippage ni impuestos.
- Tasa libre de riesgo 0, y el efectivo fuera del mercado no genera rendimiento.
- El Sharpe usa retorno compuesto en el numerador y volatilidad de retornos logarítmicos en el denominador; no es la definición más habitual.
- ^MXX es un índice de precios: no incluye dividendos ni se compra directamente.
- Solo dos activos y una sola partición temporal.
- El bootstrap supone días independientes y no conserva la autocorrelación ni las rachas de volatilidad.
- No se contó el número de operaciones.

## Pendiente

- Repetir el análisis con una acción individual.
- Contar las operaciones en el periodo de prueba.
- Bootstrap pareado de la diferencia de Sharpe contra buy & hold.
