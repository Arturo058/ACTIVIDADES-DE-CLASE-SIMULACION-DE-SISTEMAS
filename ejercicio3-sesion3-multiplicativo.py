"""
Modulo: Generacion de numeros Pseudoaleatorios
Ejercicio 3: Algoritmo congruencial multiplicativo
Formula: Xn+1 = (a * Xn) mod m
         rn = Xn / m
Descripcion: Genera numeros pseudoaleatorios uniformemente distribuidos en (0,1).
             A diferencia del mixto, este no usa constante aditiva.
"""

import pandas as pd

def generador_congruencial_multiplicativo(XO: int, a: int, m: int) -> pd.DataFrame:
    """
    Genera una secuencia de numeros pseudoaleatorios usando el metodo congruencial multiplicativo.
    
    Parametros:
    --------
    XO: int -> Semilla inicial (normalmente debe ser un numero impar)
    a: int  -> Multiplicador (debe ser > 0)
    m: int  -> Modulo de la operacion (m > XO, a)
    
    Retorna:
    ---------
    pd.DataFrame -> Tabla con los valores de Xn y los pseudoaleatorios
    """
    Xi = XO # Empezamos con el valor de la semilla que nos dieron
    historial = [] # Aqui iremos guardando los resultados vuelta tras vuelta

    # Damos tantas vueltas como el valor de 'm', ya que es el tope maximo posible
    for i in range(m):
        # 1. Aplicamos la formula multiplicativa: Xn+1 = (a * Xn) mod m
        # (El simbolo % es para sacar el residuo de la division)
        Xi_siguiente = (a * Xi) % m

        # 2. Convertimos el numero entero a un decimal entre 0 y 1 dividiendo entre 'm'
        ri = Xi_siguiente / m

        # 3. Guardamos los datos de esta iteracion en nuestra lista
        historial.append({
            'Iteracion': i + 1,
            'X_i': Xi_siguiente,
            'r_i (0,1)' : ri
        })

        # 4. Preparamos el valor de Xi para la siguiente vuelta
        Xi = Xi_siguiente

        # Si el numero vuelve a ser igual a la semilla inicial, el ciclo se cerro y ya terminamos
        if Xi == XO:
            break

    # Convertimos la lista en una tabla de Pandas para que se vea organizada
    return pd.DataFrame(historial)

# --- Bloque principal de ejecucion ---
if __name__ == "__main__":
    # Parametros asignados en la tarea para el Multiplicativo
    semilla = 13
    multiplicador = 19
    modulo = 128

    print(f"Generando secuencia con XO = {semilla}, a = {multiplicador}, m = {modulo}\n")
    df_numeros = generador_congruencial_multiplicativo(semilla, multiplicador, modulo)

    # Imprimimos la tabla sin la columna extra de indices
    print(df_numeros.to_string(index=False))
    
    # --- Evaluacion del periodo ---
    # Contamos cuantas filas tiene la tabla para saber cuantos numeros salieron
    periodo_alcanzado = len(df_numeros)
    
    # El problema nos pide evaluar si alcanza el periodo maximo esperado, que es m/4
    periodo_maximo_esperado = modulo / 4 

    print(f"\n=== Analisis del periodo ===")
    print(f"Periodo alcanzado: {periodo_alcanzado} numeros generados antes de repetirse.")
    print(f"Periodo maximo esperado (m/4): {int(periodo_maximo_esperado)}")
    
    if periodo_alcanzado == periodo_maximo_esperado:
        print("Conclusion: La secuencia SI alcanza el periodo maximo esperado.")
    else:
        print("Conclusion: La secuencia NO alcanza el periodo maximo esperado.")