"""Clases de las funciones cuya area se estima con Monte Carlo.

Cada clase sabe: evaluarse en un punto x, escribirse como texto y calcular su
integral EXACTA (solo para comparar con la estimacion; Monte Carlo no la usa).
"""
import math


class Funcion:
    nombre = "Funcion"

    def evaluar(self, x):
        raise NotImplementedError

    def integral_exacta(self, a, b):
        raise NotImplementedError

    def texto(self):
        raise NotImplementedError


def _fmt(c):
    return f"{c:g}"


class Polinomio(Funcion):
    """f(x) = a0 + a1 x + a2 x^2 + ... + an x^n   (coefs = [a0, a1, ..., an])"""
    nombre = "Polinomio"

    def __init__(self, coefs):
        if not coefs:
            raise ValueError("El polinomio necesita al menos un coeficiente.")
        self.coefs = [float(c) for c in coefs]

    @property
    def grado(self):
        return len(self.coefs) - 1

    def evaluar(self, x):
        r = 0.0
        for c in reversed(self.coefs):      # metodo de Horner
            r = r * x + c
        return r

    def _primitiva(self, x):
        return sum(c * x ** (k + 1) / (k + 1) for k, c in enumerate(self.coefs))

    def integral_exacta(self, a, b):
        return self._primitiva(b) - self._primitiva(a)

    def texto(self):
        partes = []
        for k, c in enumerate(self.coefs):
            if c == 0:
                continue
            potencia = "" if k == 0 else ("x" if k == 1 else f"x^{k}")
            partes.append(f"{_fmt(c)}{potencia}")
        return "f(x) = " + (" + ".join(partes).replace("+ -", "- ") if partes else "0")


class Exponencial(Funcion):
    """f(x) = a * b^x   (b > 0)"""
    nombre = "Exponencial"

    def __init__(self, a, b):
        if b <= 0:
            raise ValueError("En a*b^x la base b debe ser mayor que 0.")
        self.a, self.b = float(a), float(b)

    def evaluar(self, x):
        return self.a * self.b ** x

    def integral_exacta(self, a, b):
        if self.b == 1:
            return self.a * (b - a)
        return self.a * (self.b ** b - self.b ** a) / math.log(self.b)

    def texto(self):
        return f"f(x) = {_fmt(self.a)} * {_fmt(self.b)}^x"


class Trigonometrica(Funcion):
    """f(x) = a1 sen(b1 x) + a2 cos(b2 x)"""
    nombre = "Trigonometrica"

    def __init__(self, a1, b1, a2, b2):
        self.a1, self.b1, self.a2, self.b2 = map(float, (a1, b1, a2, b2))

    def evaluar(self, x):
        return self.a1 * math.sin(self.b1 * x) + self.a2 * math.cos(self.b2 * x)

    def integral_exacta(self, a, b):
        t1 = 0.0 if self.b1 == 0 else self.a1 * (math.cos(self.b1 * a) - math.cos(self.b1 * b)) / self.b1
        t2 = self.a2 * (b - a) if self.b2 == 0 else self.a2 * (math.sin(self.b2 * b) - math.sin(self.b2 * a)) / self.b2
        return t1 + t2

    def texto(self):
        return (f"f(x) = {_fmt(self.a1)} sen({_fmt(self.b1)}x) + "
                f"{_fmt(self.a2)} cos({_fmt(self.b2)}x)")
