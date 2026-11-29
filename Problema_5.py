# Estudiante: Sebastian Ascanio Ortiz 
# Grupo: 366
# Curso: Fundamentos de Programación
# Problema 5: Horas trabajadas por equipo

UMBRAL_HORAS = 40


def calcular_y_clasificar(fila):
    """Recibe [nombre, lunes, martes, miércoles, jueves, viernes] y devuelve (total, clasificacion)."""
    horas = fila[1:]
    total = sum(horas)

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def main():
    # [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo = [
        ["Juan", 8, 8, 8, 8, 8],
        ["Emanuel", 9, 9, 9, 8, 9],
        ["Sofía", 6, 7, 8, 7, 6],
        ["Diana", 10, 10, 9, 8, 9],]

    for fila in equipo:
        nombre = fila[0]
        total, clasificacion = calcular_y_clasificar(fila)
        print(f"{nombre} | Total: {total} horas | {clasificacion}")


main()
