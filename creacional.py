"""
====================================================================
Patrón CREACIONAL: Factory Method (Método Fábrica)
====================================================================

QUÉ ES:
Define una interfaz para crear un objeto, pero deja a cada subclase
decidir qué clase concreta instanciar. El cliente (quien llama) trabaja
con la interfaz del creador y nunca nombra la clase concreta del objeto
que recibe.

DÓNDE SE USA EN ESTE CASO:
El menú permite elegir el TIPO de préstamo ("Regular" o "Vip") sin
conocer las clases que lo construyen:
  - CreadorPrestamo (interfaz) declara el método fábrica crear_prestamo().
  - CreadorPrestamoRegular lo implementa creando un préstamo de 7 días.
  - CreadorPrestamoVIP lo implementa creando un préstamo de 21 días.

BENEFICIO: para agregar un tercer tipo de préstamo basta con crear otra
subclase; el menú y las demás clases no se modifican (abierto/cerrado).
"""

from abc import ABC, abstractmethod

from modelos import Prestamo


class CreadorPrestamo(ABC):
    """Interfaz del creador: declara el MÉTODO FÁBRICA."""

    @abstractmethod
    def crear_prestamo(self, libro, usuario, fecha):
        """Método fábrica: devuelve un Prestamo con las reglas del tipo."""
        ...  # cada subclase concreta decide cómo crearlo


class CreadorPrestamoRegular(CreadorPrestamo):
    """Creador concreto: préstamo regular de hasta 7 días."""

    DIAS_MAXIMOS = 7

    def crear_prestamo(self, libro, usuario, fecha):
        return Prestamo(libro, usuario, fecha, self.DIAS_MAXIMOS)


class CreadorPrestamoVIP(CreadorPrestamo):
    """Creador concreto: préstamo VIP de hasta 21 días."""

    DIAS_MAXIMOS = 21

    def crear_prestamo(self, libro, usuario, fecha):
        return Prestamo(libro, usuario, fecha, self.DIAS_MAXIMOS)
