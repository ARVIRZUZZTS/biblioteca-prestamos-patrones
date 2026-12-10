"""
====================================================================
Patrón ESTRUCTURAL: Decorator (Envoltorio)
====================================================================

QUÉ ES:
Permite añadir responsabilidades a un objeto de forma DINÁMICA creando
objetos "envoltorio" que mantienen el mismo contrato que el objeto base.
Se evita multiplicar subclases por cada combinación de funciones
(PréstamoGracia, PréstamoSeguro, PréstamoGraciaSeguro, ...).

DÓNDE SE USA EN ESTE CASO:
Al prestar un libro se envuelve el Prestamo creado por el Factory Method:
  - PrestamoConGracia:  suma 2 días a la fecha de entrega.
  - PrestamoConSeguro:  reduce la multa por retraso al 50%.
Los extras pueden apilarse (gracia + seguro) porque cada decorador envuelve
al resultado del anterior, manteniendo siempre la interfaz de Prestamo.
"""

from datetime import timedelta

from modelos import Prestamo


class PrestamoDecorator(Prestamo):
    """Decorador BASE: conserva el contrato de Prestamo y envuelve otro."""

    def __init__(self, prestamo):
        super().__init__(
            prestamo.libro,
            prestamo.usuario,
            prestamo.fecha_prestamo,
            prestamo.dias_maximos,
        )
        self._prestamo = prestamo  # objeto envuelto (composición)
        self.extras = list(prestamo.extras)  # hereda los extras ya acumulados

    @property
    def fecha_devolucion(self):
        # Delega en el préstamo envuelto; cada decorador aplica su ajuste
        # por ENCIMA de lo que ya traía (así funciona la cadena de envoltorios).
        return self._prestamo.fecha_devolucion


class PrestamoConGracia(PrestamoDecorator):
    """Decorador concreto: otorga 2 días adicionales de gracia."""

    DIAS_GRACIA = 2

    def __init__(self, prestamo):
        super().__init__(prestamo)
        self.extras.append(f"gracia (+{self.DIAS_GRACIA} días)")

    @property
    def fecha_devolucion(self):
        # Sobrescribe SOLO la fecha de entrega; retraso y multa se recalculan
        # solos porque el Prestamo base los deriva de esta fecha.
        return super().fecha_devolucion + timedelta(days=self.DIAS_GRACIA)


class PrestamoConSeguro(PrestamoDecorator):
    """Decorador concreto: seguro que cubre el 50% de la multa."""

    COBERTURA = 0.5

    def __init__(self, prestamo):
        super().__init__(prestamo)
        self.extras.append(f"seguro (multa -{int(self.COBERTURA * 100)}%)")

    def multa(self, hoy):
        # Sobrescribe SOLO el cálculo de la multa (la mitad de la original).
        return super().multa(hoy) * self.COBERTURA
