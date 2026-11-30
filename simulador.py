"""Simulacion Monte Carlo del area bajo la curva (metodo del valor medio).

Idea: si x1..xn son numeros aleatorios uniformes en [a, b], entonces
    area_i = (b - a) * f(x_i)          (area de un rectangulo de altura f(x_i))
    integral ~= promedio de las area_i
Por la ley de los grandes numeros, el promedio converge a la integral.
"""
import math
import random

N_MAX = 1_000_000


class ResultadoMC:
    """Todo lo que produce una corrida (parametros de salida del PDF)."""

    def __init__(self, funcion, a, b, n, semilla, xs, fs, areas):
        self.funcion, self.a, self.b, self.n, self.semilla = funcion, a, b, n, semilla
        self.xs, self.alturas, self.areas = xs, fs, areas          # valores aleatorios, alturas, areas
        self.estimacion = sum(areas) / n
        if n > 1:
            var = sum((ar - self.estimacion) ** 2 for ar in areas) / (n - 1)
            self.error_estandar = math.sqrt(var / n)
        else:
            self.error_estandar = 0.0
        self.ic95 = (self.estimacion - 1.96 * self.error_estandar,
                     self.estimacion + 1.96 * self.error_estandar)
        self.exacto = funcion.integral_exacta(a, b)
        self.error_abs = abs(self.estimacion - self.exacto)
        self.error_rel = self.error_abs / abs(self.exacto) if self.exacto != 0 else float("nan")
        self.exacto_en_ic = self.ic95[0] <= self.exacto <= self.ic95[1]

    def trayectoria(self, puntos=400):
        """Estimacion acumulada (n_i, promedio de las primeras n_i areas), ~'puntos' valores."""
        paso = max(1, self.n // puntos)
        suma, out = 0.0, []
        for i, ar in enumerate(self.areas, start=1):
            suma += ar
            if i % paso == 0 or i == self.n:
                out.append((i, suma / i))
        return out

    def resumen(self):
        lo, hi = self.ic95
        return "\n".join([
            f"Funcion: {self.funcion.texto()}",
            f"Intervalo [a, b] = [{self.a:g}, {self.b:g}]",
            f"Replicas (n) = {self.n}    Semilla = {self.semilla if self.semilla is not None else 'aleatoria'}",
            "",
            f"Estimacion Monte Carlo de la integral = {self.estimacion:.6f}",
            f"Error estandar                        = {self.error_estandar:.6f}",
            f"Intervalo de confianza 95%            = [{lo:.6f}, {hi:.6f}]",
            "",
            f"Valor exacto (para comparar)          = {self.exacto:.6f}",
            f"Error absoluto                        = {self.error_abs:.6f}",
            f"Error relativo                        = {self.error_rel * 100:.4f} %",
            f"El valor exacto {'SI' if self.exacto_en_ic else 'NO'} cae dentro del IC 95%.",
        ])


class SimuladorMonteCarlo:
    def __init__(self, funcion, a, b, n, semilla=None):
        if not a < b:
            raise ValueError("El intervalo debe cumplir a < b.")
        if not (isinstance(n, int) and 1 <= n <= N_MAX):
            raise ValueError(f"El numero de replicas debe ser un entero entre 1 y {N_MAX:,}.")
        self.funcion, self.a, self.b, self.n, self.semilla = funcion, a, b, n, semilla

    def ejecutar(self):
        rng = random.Random(self.semilla)
        a, b, f, ancho = self.a, self.b, self.funcion.evaluar, self.b - self.a
        xs = [a + ancho * rng.random() for _ in range(self.n)]     # valores aleatorios U(a,b)
        fs = [f(x) for x in xs]                                    # alturas f(x_i)
        areas = [ancho * h for h in fs]                            # area_i = (b-a) f(x_i)
        return ResultadoMC(self.funcion, a, b, self.n, self.semilla, xs, fs, areas)


def _estimar(funcion, a, b, n, rng):
    ancho, f = b - a, funcion.evaluar
    return ancho * sum(f(a + ancho * rng.random()) for _ in range(n)) / n


def estudio_convergencia(funcion, a, b, ns=(10, 100, 1000, 10000, 100000), reps=20, semilla=2026):
    """Repite la estimacion 'reps' veces para cada n y mide el error promedio.

    Devuelve (filas, pendiente). filas = [(n, error_abs_medio, error_estandar_medio)].
    Si el metodo converge como 1/sqrt(n), la pendiente log-log del error es ~ -0.5.
    """
    exacto = funcion.integral_exacta(a, b)
    rng = random.Random(semilla)
    filas = []
    for n in ns:
        errs = [abs(_estimar(funcion, a, b, n, rng) - exacto) for _ in range(reps)]
        filas.append((n, sum(errs) / reps))
    xs = [math.log10(n) for n, _ in filas]
    ys = [math.log10(max(e, 1e-300)) for _, e in filas]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    pendiente = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return filas, pendiente
