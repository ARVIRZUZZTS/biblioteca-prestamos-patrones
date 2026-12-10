"""
Entidades del caso de uso "Módulo de Biblioteca - Sistema de Préstamos de Libros".

Este archivo modela los datos sobre los que actúan los tres patrones de
diseño de la actividad (no implementa un patrón en sí):
  - Libro:      elemento del catálogo que se presta.
  - Usuario:    persona que puede prestar y reservar libros.
  - Prestamo:   unión de libro + usuario + fechas (Component del Decorator).
"""

from datetime import timedelta


class Libro:
    """Libro del catálogo bibliotecario."""

    def __init__(self, isbn, titulo, autor):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.disponible = True  # False mientras esté prestado

    def __str__(self):
        return f"[{self.isbn}] {self.titulo} - {self.autor}"


class Usuario:
    """Usuario registrado en la biblioteca."""

    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"


class Prestamo:
    """
    Préstamo base.

    Es el COMPONENTE del patrón Decorator (ver estructural.py): define el
    contrato que los decoradores envuelven (fecha de entrega, retraso y multa).
    """

    MULTA_POR_DIA = 1.0  # 1.0 por cada día de retraso

    def __init__(self, libro, usuario, fecha_prestamo, dias_maximos):
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo
        self.dias_maximos = dias_maximos
        self.extras = []  # extras agregados por los decoradores

    @property
    def fecha_devolucion(self):
        """Fecha límite para devolver el libro."""
        return self.fecha_prestamo + timedelta(days=self.dias_maximos)

    def dias_retraso(self, hoy):
        """Días de retraso (0 si se entrega a tiempo)."""
        return max(0, (hoy - self.fecha_devolucion).days)

    def multa(self, hoy):
        """Multa base por retraso."""
        return self.dias_retraso(hoy) * self.MULTA_POR_DIA

    def resumen(self):
        """Texto del préstamo para mostrar en pantalla."""
        extras = f" | extras: {', '.join(self.extras)}" if self.extras else ""
        return (
            f"{self.usuario} -> {self.libro.titulo}"
            f" | entrega: {self.fecha_devolucion}{extras}"
        )
