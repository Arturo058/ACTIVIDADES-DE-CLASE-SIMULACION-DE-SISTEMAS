"""
Modulo: Generacion de numeros Pseudoaleatorios
Ejercicio 4: Generador Congruencial Mixto
"""

import pandas as pd

def generador_congruencial_mixto_50(XO: int, a: int, c: int, m: int) -> tuple:
    Xi = XO # Empezamos con el valor de la semilla
    historial = [] 
    periodo_encontrado = None # Variable para guardar en que vuelta se repite

    # Damos exactamente 50 vueltas porque asi lo pide el ejercicio
    for i in range(50):
        # 1. Aplicamos la formula del metodo mixto
        Xi_siguiente = (a * Xi + c) % m

        # 2. Convertimos el numero a un decimal entre 0 y 1
        ui = Xi_siguiente / m

        # 3. Guardamos los datos de esta vuelta
        historial.append({
            'Iteracion': i + 1,
            'X_i': Xi_siguiente,
            'U_i (0,1)' : ui
        })

        # 4. Verificamos si el numero resultante es igual a la semilla inicial
        # Si es igual y aun no habiamos registrado el periodo, lo guardamos
        if Xi_siguiente == XO and periodo_encontrado is None:
            periodo_encontrado = i + 1

        # 5. Actualizamos el valor de Xi para la siguiente vuelta
        Xi = Xi_siguiente

    # Convertimos la lista en tabla y devolvemos ambos datos (tabla y periodo)
    return pd.DataFrame(historial), periodo_encontrado


# --- Bloque principal de ejecucion ---
if __name__ == "__main__":
    # Parametros asignados en clase
    semilla = 27
    multiplicador = 17
    constante_c = 43
    modulo = 100

    print(f"Parametros: XO={semilla}, a={multiplicador}, c={constante_c}, m={modulo}\n")
    
    # Ejecutamos la funcion que ahora nos devuelve la tabla de 50 y el periodo
    df_50_numeros, el_periodo = generador_congruencial_mixto_50(semilla, multiplicador, constante_c, modulo)

    print("=== Lista de 50 numeros pseudoaleatorios ===")
    # Imprimimos los 50 numeros (veras que se repiten en bloques)
    print(df_50_numeros.to_string(index=False))
    
    print(f"\n=== Identificacion del periodo ===")
    print(f"El periodo de la secuencia es: {el_periodo}")
    print("(Esto significa que la secuencia genera solo esa cantidad de numeros diferentes antes de empezar a repetirse infinitamente).")