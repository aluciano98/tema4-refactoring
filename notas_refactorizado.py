"""
notas_refactorizado.py
Autor: Agustín (aluciano98)
Fecha: 01/03/2026
Descripción: Programa para mostrar notas de alumnos, calcular medias y evaluar calificaciones.
             Refactorizado para eliminar código duplicado, mejorar legibilidad y documentado.
"""

def calcular_media(nota1, nota2, nota3):
    """
    Calcula la media aritmética de tres notas.
    
    Args:
        nota1 (float): Primera nota del alumno.
        nota2 (float): Segunda nota del alumno.
        nota3 (float): Tercera nota del alumno.
    
    Returns:
        float: Media de las tres notas (0 a 10).
    """
    return (nota1 + nota2 + nota3) / 3


def evaluar_aprobado(media):
    """
    Evalúa si un alumno está aprobado o suspendido.
    
    Args:
        media (float): La media del alumno.
    
    Returns:
        bool: True si aprobado, False si suspendido.
    """
    if media >= 5:
        print("aprobado")
        return True
    else:
        print("suspendido")
        return False


def mostrar_alumno(nombre, nota1, nota2, nota3):
    """
    Muestra la información de un alumno: nombre, notas, media y calificación.
    
    Args:
        nombre (str): Nombre del alumno.
        nota1 (float): Primera nota.
        nota2 (float): Segunda nota.
        nota3 (float): Tercera nota.
    """
    print("Alumno: " + nombre)
    print("Nota 1: " + str(nota1))
    print("Nota 2: " + str(nota2))
    print("Nota 3: " + str(nota3))

    media = calcular_media(nota1, nota2, nota3)  # Reutiliza la función para calcular media
    print("Media: " + str(media))

    # Mostrar calificación usando condicionales organizadas
    if media >= 9:
        print("Sobresaliente")
    elif media >= 7:
        print("Notable")
    elif media >= 5:
        print("Aprobado")
    else:
        print("Suspenso")

    print("----------------------")


def main():
    mostrar_alumno("Ana García", 8, 7, 9)
    mostrar_alumno("Luis Pérez", 4, 5, 3)
    mostrar_alumno("Marta Gómez", 6, 7, 5)


if __name__ == "__main__":
    main()