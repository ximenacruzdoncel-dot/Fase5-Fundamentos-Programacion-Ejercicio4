# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Ximena Cruz Doncel
# Ejercicio 4: Clasificación de títulos de una videoteca

# Constantes para los criterios de selección
CALIFICACION_MINIMA = 8.0
ANIO_MINIMO = 2020

# Matriz de películas
peliculas = [
    ["Interstellar", 2014, 8.7, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Dune: Parte Dos", 2024, 8.8, "Ciencia ficción"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["The Batman", 2022, 8.0, "Acción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Top Gun: Maverick", 2022, 8.3, "Acción"]
]

# Función para contar las películas que cumplen los criterios
def contar_peliculas(matriz, calificacion_minima, anio_minimo):

    contador = 0

    for pelicula in matriz:

        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        if calificacion >= calificacion_minima and anio >= anio_minimo:

            contador += 1
            estado = "Cumple"

        else:

            estado = "No cumple"

        print(f"{titulo:<22}{anio:<8}{calificacion:<10}{genero:<18}{estado}")

    return contador


# Presentación del programa
print("=" * 75)
print("REPORTE DE POPULARIDAD Y ACTUALIDAD DE PELÍCULAS")
print("=" * 75)

print(f"Calificación mínima: {CALIFICACION_MINIMA}")
print(f"Año mínimo de lanzamiento: {ANIO_MINIMO}")

print("-" * 75)

print(f"{'Título':<22}{'Año':<8}{'Nota':<10}{'Género':<18}{'Estado'}")

print("-" * 75)

# Llamado de la función
total = contar_peliculas(
    peliculas,
    CALIFICACION_MINIMA,
    ANIO_MINIMO
)

# Presentación del resultado final
print("-" * 75)
print(f"Total de películas registradas: {len(peliculas)}")
print(f"Total de películas que cumplen los criterios: {total}")
print("=" * 75)
print("Fin del reporte.")
