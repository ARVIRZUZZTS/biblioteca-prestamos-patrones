"""
Módulo de Biblioteca - Sistema de Préstamos de Libros (Actividad 10).

Caso de uso: módulo de biblioteca para listar, prestar, devolver y reservar
libros desde la terminal, aplicando tres patrones de diseño GoF:

  - Creacional:    Factory Method  -> creacional.py (tipos de préstamo)
  - Estructural:   Decorator      -> estructural.py (extras del préstamo)
  - Comportamiento: Observer      -> comportamiento.py (avisos al devolver)

Ejecutar:  python main.py
"""

from datetime import date, timedelta

from modelos import Libro, Usuario
from creacional import CreadorPrestamoRegular, CreadorPrestamoVIP
from estructural import PrestamoConGracia, PrestamoConSeguro
from comportamiento import ObservableBiblioteca, ReservaLibro


class Biblioteca(ObservableBiblioteca):
    """
    Biblioteca: catálogo, usuarios y préstamos.
    Hereda de ObservableBiblioteca por ser el SUJETO del patrón Observer.
    """

    def __init__(self):
        super().__init__()
        self.libros = [
            Libro("L01", "El Quijote", "Miguel de Cervantes"),
            Libro("L02", "Cien años de soledad", "Gabriel García Márquez"),
            Libro("L03", "El principito", "Antoine de Saint-Exupéry"),
        ]
        self.usuarios = [
            Usuario("U01", "Ana Torres"),
            Usuario("U02", "Luis Gómez"),
        ]
        self.prestamos = []

        # Catálogo de creadores: el menú elige el TIPO de préstamo sin conocer
        # la clase concreta -> esto es el patrón Factory Method.
        self.creadores = {
            "1": ("Regular (7 días)", CreadorPrestamoRegular()),
            "2": ("Vip (21 días)", CreadorPrestamoVIP()),
        }

        # -------- Datos de demostración -------------------------------------
        # Préstamo de Ana con 10 días de antigüedad (regular: 7) => 3 de retraso.
        prestamo = CreadorPrestamoRegular().crear_prestamo(
            self.libros[1], self.usuarios[0], date.today() - timedelta(days=10)
        )
        self.prestamos.append(prestamo)
        self.libros[1].disponible = False
        # Luis reservó ese libro: queda suscrito como OBSERVADOR (Observer).
        self.suscribir(ReservaLibro(self.usuarios[1], self.libros[1]))
        # ---------------------------------------------------------------------


# --------------------------------------------------------------------------
# Funciones del menú
# --------------------------------------------------------------------------
def pedir(texto, opciones=None):
    """Lee una opción; vuelve a pedir si el dato no es válido."""
    while True:
        dato = input(texto).strip()
        if opciones is None or dato in opciones:
            return dato
        print("   Opción no válida, intente de nuevo.")


def listar_libros(bib):
    print("\n--- CATÁLOGO DE LIBROS ---")
    for libro in bib.libros:
        estado = "DISPONIBLE" if libro.disponible else "PRESTADO"
        print(f"   {libro}  [{estado}]")


def listar_prestamos(bib):
    for indice, prestamo in enumerate(bib.prestamos, 1):
        print(f"   {indice}) {prestamo.resumen()}")


def elegir_usuario(bib, texto="   Código del usuario: "):
    print("\n--- USUARIOS ---")
    for usuario in bib.usuarios:
        print(f"   {usuario.codigo}) {usuario}")
    codigo = pedir(texto, [u.codigo for u in bib.usuarios])
    return next(u for u in bib.usuarios if u.codigo == codigo)


def prestar_libro(bib):
    """Presta un libro eligiendo TIPO (Factory Method) y EXTRAS (Decorator)."""
    listar_libros(bib)
    isbn = pedir("   ISBN del libro a prestar: ")
    libro = next((l for l in bib.libros if l.isbn == isbn and l.disponible), None)
    if libro is None:
        print("   Libro no encontrado o no disponible.")
        return

    usuario = elegir_usuario(bib)

    print("\n--- TIPO DE PRÉSTAMO (Factory Method) ---")
    for clave, (nombre, _) in bib.creadores.items():
        print(f"   {clave}) {nombre}")
    tipo = pedir("   Elija el tipo: ", list(bib.creadores))
    prestamo = bib.creadores[tipo][1].crear_prestamo(libro, usuario, date.today())

    print("\n--- EXTRAS (Decorator) ---")
    print("   0) ninguno   1) gracia (+2 días)   2) seguro (multa -50%)   3) ambos")
    extra = pedir("   Elija el extra: ", ["0", "1", "2", "3"])
    if extra in ("1", "3"):
        prestamo = PrestamoConGracia(prestamo)          # se envuelve el préstamo
    if extra in ("2", "3"):
        prestamo = PrestamoConSeguro(prestamo)          # se envuelve de nuevo

    libro.disponible = False
    bib.prestamos.append(prestamo)
    print(f"\n   Préstamo registrado -> {prestamo.resumen()}")


def devolver_libro(bib):
    """Devuelve un libro, calcula la multa y notifica a los reservistas."""
    if not bib.prestamos:
        print("\n   No hay préstamos activos.")
        return
    print("\n--- PRÉSTAMOS ACTIVOS ---")
    listar_prestamos(bib)
    opciones = [str(i) for i in range(1, len(bib.prestamos) + 1)]
    indice = int(pedir("   Número del préstamo a devolver: ", opciones))
    prestamo = bib.prestamos.pop(indice - 1)

    hoy = date.today()
    retraso = prestamo.dias_retraso(hoy)
    prestamo.libro.disponible = True

    print(f"\n   Devolución de '{prestamo.libro.titulo}' registrada.")
    if retraso:
        print(f"   Retraso: {retraso} día(s) -> multa: {prestamo.multa(hoy):.2f}")
    else:
        print("   Entregado a tiempo -> sin multa.")

    print("   Notificando a los interesados (Observer):")
    bib.notificar(prestamo.libro)  # los observadores imprimen su aviso


def reservar_libro(bib):
    """Reserva un libro: el usuario queda suscrito (Observer)."""
    listar_libros(bib)
    isbn = pedir("   ISBN del libro a reservar: ")
    libro = next((l for l in bib.libros if l.isbn == isbn), None)
    if libro is None:
        print("   Libro no encontrado.")
        return
    usuario = elegir_usuario(bib, "   Código del reservista: ")
    bib.suscribir(ReservaLibro(usuario, libro))
    print(f"   {usuario.nombre} quedó suscrito: "
          f"se le avisará cuando '{libro.titulo}' se devuelva.")


def main():
    bib = Biblioteca()
    opciones = ["1", "2", "3", "4", "5", "0"]
    while True:
        print("\n=========== BIBLIOTECA - SISTEMA DE PRÉSTAMOS ===========")
        print("   1) Listar libros          4) Reservar libro (Observer)")
        print("   2) Prestar libro          5) Ver préstamos activos")
        print("   3) Devolver libro         0) Salir")
        opcion = pedir("   Seleccione una opción: ", opciones)

        if opcion == "1":
            listar_libros(bib)
        elif opcion == "2":
            prestar_libro(bib)
        elif opcion == "3":
            devolver_libro(bib)
        elif opcion == "4":
            reservar_libro(bib)
        elif opcion == "5":
            print("\n--- PRÉSTAMOS ACTIVOS ---")
            listar_prestamos(bib)
        else:
            print("\n   Hasta luego.")
            break


if __name__ == "__main__":
    main()
