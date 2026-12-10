"""
====================================================================
Patrón DE COMPORTAMIENTO: Observer (Observador)
====================================================================

QUÉ ES:
Define una dependencia uno-a-muchos entre objetos: cuando uno cambia de
estado, todos los suscritos reciben una notificación automática. El sujeto
no conoce a sus observadores en concreto, solo sabe que deben implementar
el método de actualización.

DÓNDE SE USA EN ESTE CASO:
  - ObservableBiblioteca es el SUJETO (lo usa la clase Biblioteca de main.py).
  - ReservaLibro es el OBSERVADOR concreto: un usuario que reservó un título.
Cuando se RESERVA un libro se suscribe un observador; al DEVOLVERLO la
biblioteca llama a notificar() y cada interesado recibe el aviso
"ya está disponible", sin que el código de devolución sepa quién está
interesado.
"""


class ObservableBiblioteca:
    """Sujeto observable: mantiene la lista de observadores y los avisa."""

    def __init__(self):
        self.observadores = []

    def suscribir(self, observador):
        """Agrega un observador si aún no estaba suscrito."""
        if observador not in self.observadores:
            self.observadores.append(observador)

    def desuscribir(self, observador):
        """Elimina un observador de la lista."""
        if observador in self.observadores:
            self.observadores.remove(observador)

    def notificar(self, libro):
        """Avisa a todos los observadores: el libro está disponible."""
        for observador in list(self.observadores):  # copia: se puede desuscribir al avisar
            observador.actualizar(libro)


class ReservaLibro:
    """Observador concreto: usuario que reservó un título específico."""

    def __init__(self, usuario, libro):
        self.usuario = usuario
        self.libro = libro

    def actualizar(self, libro_devuelto):
        """Método de actualización: solo reacciona al libro que reservó."""
        if libro_devuelto.isbn == self.libro.isbn:
            print(
                f"   >> AVISO para {self.usuario.nombre}: "
                f"el libro '{libro_devuelto.titulo}' ya está disponible"
            )
