# backtest-en-diez-preguntas

Código de la serie «Cómo evaluar un backtest en diez preguntas»: una carpeta por artículo, con los cuadernos que rehacen sus figuras y comprueban sus cifras. Los artículos se publican en [Substack](https://jorgecbarriosmuriel.substack.com).

*Code for the series “How to Evaluate a Backtest in Ten Questions”: one folder per article. The notebooks are written in Spanish.*

| Artículo | Pregunta | Carpeta | Qué hay |
|---|---|---|---|
| 1. [La ilusión del backtest perfecto](https://jorgecbarriosmuriel.substack.com/p/la-ilusion-del-backtest-perfecto) | ¿Simular el pasado equivale a un experimento? | [`01-ilusion-del-backtest-perfecto`](01-ilusion-del-backtest-perfecto) | `bitcoin-media-45.ipynb`: la regla de la media de 45 días sobre Bitcoin |
| 2. [Data snooping: el sesgo que infla tu backtest](https://jorgecbarriosmuriel.substack.com/p/data-snooping-el-sesgo-que-infla) | ¿Cuántas veces puedo mirar la reserva? | [`02-data-snooping`](02-data-snooping) | `mirar-la-reserva.ipynb`: la simulación. `plantilla-tu-liston.ipynb`: para calcular tu listón |
| 3. [El error de estimación del ratio de Sharpe: cuánto puede explicar el azar](https://jorgecbarriosmuriel.substack.com/p/el-error-de-estimacion-del-ratio) | Si pruebo una sola regla y no tiene ventaja, ¿qué Sharpe puede darme la suerte según los años de datos? | [`03-error-del-sharpe`](03-error-del-sharpe) | `suerte-y-anios.ipynb`: la simulación y una celda para tu Sharpe y tus años. `figura.py`: la figura |
| 4. [Falsos positivos en el backtesting: los límites del p-valor](https://jorgecbarriosmuriel.substack.com/p/falsos-positivos-lo-que-el-p-valor) | Si mi regla pasa el listón, ¿es buena? | [`04-falsos-positivos`](04-falsos-positivos) | `pasar-el-liston.ipynb`: las cuentas y las simulaciones. `figura.py`: la figura |
| 5. [Sesgo de selección: el Sharpe esperado por azar al probar muchas reglas](https://jorgecbarriosmuriel.substack.com/p/sesgo-de-seleccion-el-sharpe-esperado) | ¿Y si probé muchas y solo enseño la ganadora? | [`05-sesgo-de-seleccion`](05-sesgo-de-seleccion) | `la-mejor-de-muchas.ipynb`: los cálculos, las simulaciones y una celda para tus intentos y tus años. `figura.py`: las tres figuras |

## Cómo se usa

Cada cuaderno se ejecuta de arriba abajo con Python y `numpy`, `pandas` y `matplotlib`. El de Bitcoin descarga además los precios con `yfinance`: aquí no se guardan datos de mercado. Los de los artículos terminan comparando sus resultados con las cifras del texto, y avisan si algo no coincide.

*Esto es divulgación y opinión personal. No es asesoramiento ni una recomendación de inversión.* Licencia MIT.
