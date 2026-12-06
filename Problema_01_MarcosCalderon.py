"""
Problema 1 - Nivel de compromiso de sesiones de clientes
Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Estudiante: Marcos Leonardo Calderon Morantes - 1022361244
Grupo: 213022A_2204

Una matriz almacena las sesiones de clientes en una plataforma digital.
Cada fila tiene el formato:

    [ID del cliente, Duración de la sesión (segundos), Número de clics]

El programa clasifica el compromiso de cada sesión según estas reglas:
    - "Alto":  duración > 180 segundos  Y  clics > 8
    - "Bajo":  duración < 60 segundos   O  clics < 3
    - "Medio": cualquier otro caso

y muestra un informe con el ID del cliente y su clasificación final.
"""

# Umbrales de la lógica de negocio (constantes con nombre, no números mágicos)
DURACION_ALTA = 180     # segundos: por encima de este valor la sesión es larga
CLICS_ALTOS = 8         # por encima de este valor hay muchos clics
DURACION_BAJA = 60      # segundos: por debajo de este valor la sesión es corta
CLICS_BAJOS = 3         # por debajo de este valor hay pocos clics

# Posición de cada dato dentro de una fila de la matriz
COL_ID = 0
COL_DURACION = 1
COL_CLICS = 2

NIVELES = ("Alto", "Medio", "Bajo")
OPCION_SALIR = 3


def crear_matriz_sesiones():
    """Crea la matriz inicial con las sesiones registradas.

    Se incluyen sesiones con valores justo en los límites (180 s, 60 s,
    8 clics y 3 clics) para comprobar que las comparaciones son estrictas.

    Returns:
        list[list]: matriz de sesiones [ID, duración, clics].
    """
    sesiones = [
        ["C001", 245, 12],   # duración y clics altos
        ["C002", 45, 10],    # duración menor a 60 -> Bajo
        ["C003", 120, 5],    # valores intermedios -> Medio
        ["C004", 300, 2],    # clics menores a 3 -> Bajo
        ["C005", 180, 9],    # 180 no es mayor a 180 -> Medio
        ["C006", 200, 8],    # 8 no es mayor a 8 -> Medio
        ["C007", 60, 3],     # 60 y 3 no son menores al límite -> Medio
        ["C008", 181, 9],    # justo por encima de ambos límites -> Alto
    ]
    return sesiones


def clasificar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso de una sesión.

    Args:
        duracion (int): duración de la sesión en segundos.
        clics (int): número de clics realizados en la sesión.

    Returns:
        str: "Alto", "Bajo" o "Medio".
    """
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    return "Medio"


def generar_informe(sesiones):
    """Recorre la matriz y clasifica cada sesión.

    Args:
        sesiones (list[list]): matriz de sesiones [ID, duración, clics].

    Returns:
        list[list[str]]: matriz de resultados [ID del cliente, clasificación].
    """
    informe = []
    for fila in sesiones:
        nivel = clasificar_compromiso(fila[COL_DURACION], fila[COL_CLICS])
        informe.append([fila[COL_ID], nivel])
    return informe


def contar_por_nivel(informe):
    """Cuenta cuántas sesiones hay en cada nivel de compromiso.

    Args:
        informe (list[list[str]]): resultados [ID, clasificación].

    Returns:
        dict: cantidad de sesiones por nivel, p. ej. {"Alto": 2, ...}.
    """
    conteo = {}
    for nivel in NIVELES:
        conteo[nivel] = 0
    for fila in informe:
        conteo[fila[1]] += 1
    return conteo


def mostrar_informe(sesiones):
    """Imprime el informe de compromiso y un resumen por nivel.

    Args:
        sesiones (list[list]): matriz de sesiones [ID, duración, clics].
    """
    informe = generar_informe(sesiones)
    print("\n========== INFORME DE COMPROMISO ==========")
    print(f"{'ID Cliente':<12}{'Duración (s)':>13}{'Clics':>8}   Compromiso")
    print("-" * 46)
    for indice in range(len(sesiones)):
        fila = sesiones[indice]
        print(f"{fila[COL_ID]:<12}{fila[COL_DURACION]:>13}{fila[COL_CLICS]:>8}   "
              f"{informe[indice][1]}")
    print("-" * 46)

    conteo = contar_por_nivel(informe)
    print(f"Total de sesiones evaluadas: {len(informe)}")
    for nivel in NIVELES:
        print(f"  Compromiso {nivel:<6}: {conteo[nivel]}")


def leer_entero_no_negativo(mensaje):
    """Pide un número entero mayor o igual a cero hasta que sea válido.

    Args:
        mensaje (str): texto que se muestra al pedir el dato.

    Returns:
        int: el número digitado por el usuario.
    """
    while True:
        texto = input(mensaje).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Error: debe digitar un número entero.")
            continue
        if valor < 0:
            print("Error: el valor no puede ser negativo.")
            continue
        return valor


def id_existe(sesiones, id_cliente):
    """Indica si un ID de cliente ya está registrado en la matriz.

    Args:
        sesiones (list[list]): matriz de sesiones.
        id_cliente (str): ID que se quiere buscar.

    Returns:
        bool: True si el ID ya existe; False en caso contrario.
    """
    for fila in sesiones:
        if fila[COL_ID] == id_cliente:
            return True
    return False


def registrar_sesion(sesiones):
    """Agrega una nueva sesión a la matriz con datos validados.

    Args:
        sesiones (list[list]): matriz de sesiones (se modifica).
    """
    print("\n--- REGISTRAR NUEVA SESIÓN ---")
    id_cliente = input("ID del cliente: ").strip().upper()
    if id_cliente == "":
        print("Error: el ID no puede estar vacío.")
        return
    if id_existe(sesiones, id_cliente):
        print(f"Error: ya existe una sesión con el ID {id_cliente}.")
        return
    duracion = leer_entero_no_negativo("Duración de la sesión (segundos): ")
    clics = leer_entero_no_negativo("Número de clics: ")
    sesiones.append([id_cliente, duracion, clics])
    nivel = clasificar_compromiso(duracion, clics)
    print(f"Sesión registrada. Compromiso de {id_cliente}: {nivel}.")


def mostrar_menu():
    """Imprime las opciones del menú principal."""
    print("\n===========================================")
    print("   Evaluación de compromiso de sesiones")
    print("===========================================")
    print("1. Mostrar informe de compromiso.")
    print("2. Registrar una nueva sesión.")
    print("3. Salir.")


def menu_principal():
    """Ejecuta el menú hasta que el usuario elige Salir."""
    sesiones = crear_matriz_sesiones()
    opcion = 0
    while opcion != OPCION_SALIR:
        mostrar_menu()
        try:
            texto = input("Seleccione una opción: ").strip()
            if not texto.isdigit():
                print("Opción no válida: digite un número del 1 al 3.")
                continue
            opcion = int(texto)
            if opcion == 1:
                mostrar_informe(sesiones)
            elif opcion == 2:
                registrar_sesion(sesiones)
            elif opcion == OPCION_SALIR:
                print("\nInforme final:")
                mostrar_informe(sesiones)
                print("\n¡Gracias por usar el sistema!")
            else:
                print("Opción no reconocida: digite un número del 1 al 3.")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida. Se cierra el sistema.")
            opcion = OPCION_SALIR


if __name__ == "__main__":
    menu_principal()
