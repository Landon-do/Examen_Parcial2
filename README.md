# Monte Carlo · Área bajo la curva

Optimización Estocástica (MA2004B) · Tec de Monterrey

Estima el área bajo una curva con simulación Monte Carlo (método del valor medio):
`área_i = (b − a)·f(x_i)` con `x_i ~ Uniforme(a, b)`, y la estimación es el promedio de las áreas.

- **Interfaz web:** abre `index.html` (o la página de GitHub Pages de este repositorio). Funciona en el navegador, sin instalar nada.
- **Notebook:** `notebook/MonteCarlo_Area_Curva.ipynb` (clases, parámetros de entrada, salidas, gráficas, convergencia y conclusiones).
- **Clases en Python:** `python/funciones.py` y `python/simulador.py`.
- **Conclusiones de convergencia:** `Conclusiones_convergencia.txt` y `convergencia.png`.

Funciones: polinomio de grado n, exponencial `a·b^x` y trigonométrica `a1·sen(b1x) + a2·cos(b2x)`.

Entradas: parámetros de la función, intervalo [a, b], réplicas n y semilla.
Salidas: valores aleatorios, alturas, áreas, estimación, error estándar, IC 95 %, comparación con el valor exacto y estudio de convergencia.

## Publicar la interfaz en GitHub Pages
1. Crea un repositorio público en GitHub (por ejemplo `montecarlo-area-curva`) y sube todos estos archivos (botón *Add file → Upload files*).
2. Ve a *Settings → Pages*. En *Build and deployment* elige *Deploy from a branch*, rama `main`, carpeta `/ (root)` y guarda.
3. En uno o dos minutos la interfaz queda en `https://TU_USUARIO.github.io/montecarlo-area-curva/`.

## Abrir el notebook en Colab
`https://colab.research.google.com/github/TU_USUARIO/montecarlo-area-curva/blob/main/notebook/MonteCarlo_Area_Curva.ipynb`
