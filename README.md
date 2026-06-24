# Proyecto Python: Consolidación de Lista Maestra para Audioguía de Museo

Este repositorio contiene un proyecto práctico desarrollado en Python enfocado en el manejo avanzado de estructuras de datos compuestas para simular la organización de una exposición artística. El script automatiza el emparejamiento cronológico de obras de arte, la inserción dinámica de nuevas piezas al inventario y la generación de una lista maestra bidimensional que vincula cada obra y su fecha con un número identificador único de recorrido.

---

## Código Python del Proyecto

El programa genera de manera estructurada las relaciones de datos necesarias para coordinar el catálogo de la exposición:

```python
# Catálogo inicial de obras de arte y sus respectivas fechas de creación
paintings = ['The Two Fridas', 'My Dress Hangs Here', 'Tree of Hope', 'Self Portrait With Monkeys']
dates = [1939, 1933, 1946, 1940]

# Combinación inicial en pares ordenados (Obra, Año)
paintings_dates = list(zip(paintings, dates))

# Inserción dinámica de nuevas piezas que se incorporan a la exposición
paintings_dates.append(('The Broken Column', 1944)) 
paintings_dates.append(('The Wounded Deer', 1946))
paintings_dates.append(('Me and My Doll', 1937))

# Generación secuencial de los números identificadores de la audioguía
audio_tour_number = list(range(1, 8)) 

# Consolidación final en la Lista Maestra (ID, (Obra, Año))
master_list = list(zip(audio_tour_number, paintings_dates))

# Impresión de control de las estructuras en la terminal
print(paintings_dates)
print(len(paintings))
print(audio_tour_number)
print(master_list)

```

---

## Arquitectura de la Lista Maestra de Datos

La ejecución del script anida una tupla dentro de otra lista de control. A nivel de base de datos en memoria, la estructura bidimensional final de `master_list` se organiza bajo el siguiente esquema jerárquico:

| ID de Audioguía (`audio_tour_number`) | Sub-Tupla de Datos de la Obra (`paintings_dates`) | Obra de Arte Relacionada | Año de Lanzamiento |
| --- | --- | --- | --- |
| `1` | `('The Two Fridas', 1939)` | The Two Fridas | 1939 |
| `2` | `('My Dress Hangs Here', 1933)` | My Dress Hangs Here | 1933 |
| `3` | `('Tree of Hope', 1946)` | Tree of Hope | 1946 |
| `4` | `('Self Portrait With Monkeys', 1940)` | Self Portrait With Monkeys | 1940 |
| `5` | `('The Broken Column', 1944)` | The Broken Column | 1944 |
| `6` | `('The Wounded Deer', 1946)` | The Wounded Deer | 1946 |
| `7` | `('Me and My Doll', 1937)` | Me and My Doll | 1937 |

---

## Conceptos Técnicos Aplicados

* **Estructuras Anidadas (Tuplas dentro de Listas)**: Al combinar elementos preexistentes que ya son tuplas dentro de un nuevo `zip()`, Python genera una colección multidimensional donde cada celda almacena un tipo de dato compuesto, manteniendo la integridad del bloque informativo.
* **Función Integrada `range()**`: Generador secuencial eficiente. `range(1, 8)` define un intervalo numérico cerrado en su extremo inferior (1) y abierto en el superior (8), produciendo exactamente los enteros del 1 al 7 para automatizar los identificadores.
* **Persistencia Mutable (`.append()`)**: Permite que el catálogo base de datos crezca en tiempo de ejecución de manera ordenada al final de la colección sin romper los enlaces previamente creados por el asignador paralelo.


Ahora que ya tienes todos los proyectos subidos en repositorios separados, ¿pasamos a crear el repositorio indexador del perfil para que sirva de portada formal y los ordene a todos?

```
