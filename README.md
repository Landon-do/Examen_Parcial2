# Examen Parcial2

Estima el área bajo una curva con simulación Monte Carlo (método del valor medio):
`área_i = (b − a)·f(x_i)` con `x_i ~ Uniforme(a, b)`, y la estimación es el promedio de las áreas.

- **Interfaz web:** abre `index.html` (o la página de GitHub Pages de este repositorio). Funciona en el navegador, sin instalar nada.
- **Notebook principal (examen):** `Colab_Parcial2.ipynb` (clases, entrada/salida, gráfica, convergencia con las tres funciones y conclusiones).
- **Notebook extra:** `MonteCarlo_Area_Curva.ipynb` (versión completa de apoyo).
- **Clases en Python:** `funciones.py` y `simulador.py`.
- **Conclusiones de convergencia:** `Conclusiones_convergencia.txt` y `convergencia.png`.

Funciones: polinomio de grado n, exponencial `a·b^x` y trigonométrica `a1·sen(b1x) + a2·cos(b2x)`.

Entradas: parámetros de la función, intervalo [a, b], réplicas n y semilla.
Salidas: valores aleatorios, alturas, áreas, estimación, error estándar, IC 95 %, comparación con el valor exacto y estudio de convergencia.



## Enlaces
- Interfaz web (GitHub Pages): https://landon-do.github.io/examen_parcial2/
- Notebook en Colab: https://colab.research.google.com/github/Landon-do/examen_parcial2/blob/main/Colab_Parcial2.ipynb
