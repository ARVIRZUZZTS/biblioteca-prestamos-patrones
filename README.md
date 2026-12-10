# Módulo de Biblioteca - Sistema de Préstamos de Libros

**Actividad 10 — Patrones de Diseño** (Creacionales, Estructurales y de Comportamiento).

## Caso de uso

Módulo de biblioteca para gestionar préstamos de libros por terminal: listar el
catálogo, prestar libros (con tipo de préstamo y extras), devolverlos (calculando
multa por retraso y notificando a los interesados) y reservar libros.

## Patrones aplicados

| Patrón | Categoría | Archivo | Aplicación en el caso |
|---|---|---|---|
| Factory Method | Creacional | `creacional.py` | `CreadorPrestamo` crea préstamos **Regular (7 días)** o **Vip (21 días)** según el tipo elegido, sin que el menú conozca la clase concreta |
| Decorator | Estructural | `estructural.py` | Se envuelve el préstamo con extras **Gracia (+2 días)** y **Seguro (multa -50%)**, que se apilan dinámicamente |
| Observer | Comportamiento | `comportamiento.py` | Al **devolver** un libro, la biblioteca notifica a los usuarios que lo tenían **reservado** |

## Requisitos

- Python 3.10 o superior (probado con Python 3.11.9)
- Sin librerías externas

## Ejecución

```bash
python main.py
```

## Estructura

```
.
├── main.py             # menú terminal, clase Biblioteca y datos de demostración
├── modelos.py          # entidades: Libro, Usuario, Prestamo
├── creacional.py       # patrón Factory Method
├── estructural.py      # patrón Decorator
├── comportamiento.py   # patrón Observer
└── README.md
```
