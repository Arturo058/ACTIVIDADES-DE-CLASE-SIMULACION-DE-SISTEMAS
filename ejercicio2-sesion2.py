"""
    Modulo Generacion de numero Pseudoaleatorios
    Ejercicio 2: Algoritmos congruecial misto (lineal)
    Formula: Xn+1 =(a * Xn + c) mod m
              rn = Xn / m 
    Descripcion: Gnera numeros psedoaleatorios uniformemente dsitribuidos en (0,1) mediante relaciones de recurrencia modular
"""

import pandas as pd

def generador_congruencia_mixto(XO : int, a : int, c: int, m : int ) -> pd.DataFrame:

    """
    Genera una secuencia de numeros pseudoaleatorios usando el metodo congruencial mixto.
    Parametros:
    --------
    XO: int  --> Semilla nicila (debe ser 0)
    a: int -> Multiplicador (deb ser > 0)
    c: int -> Constante adictiva o incremento (debe ser  > 0
    m: int -> Modulo de la operacion (m > XO, a, c))

    Retorna:
    ---------
    pd.DataFrame -> Tabla con los valores de Xn y los pseudo aleatorios 

    """
    Xi = XO # Asignamos el valor actual de la semilla
    historial = [] # Lista para guardar los registros en cada paso

    #el perdiodo maximo posible de este generador es 'm'
    for i in range(m):
    #1. aplicamos la formula congruencial: xn+1 = (a * Xn +c) mos m
        Xi_siguiente = (a * Xi + c) % m

        #2. normalizamos el entero obtenido para llevarlo al intervalo (0,1)
        ri = Xi_siguiente / m

        #3 guardamos los resultados de la iteacion actual
        historial.append({
            'Iteracion': i + 1,
            'X_i': Xi_siguiente,
            'r_i (0,1)' : ri
        })

        #4 actualizamos el vaor de ix para la siguiente iteracion
        Xi = Xi_siguiente

        #si volvemos a obtener el numero de la semilla inicial el ciclo se repite 
        if Xi == XO:
            break

    return pd.DataFrame(historial)

# ---Bloque principal de ejcucion---
if __name__ == "__main__":
   #parametros probados en clase XO = 4, a = 5, c = 7 m = 8
   semilla = 4
   multiplicador = 5
   constante_c = 7
   modulo = 8

   print(f"Generador secuencia con XO = {semilla}, a = {multiplicador} c = {constante_c}, m = {modulo}\n")
   df_numeros = generador_congruencia_mixto(semilla, multiplicador, constante_c, modulo)

   #imprimimos la tabla formateada
   print(df_numeros.to_string(index=False))
   print(f"\nperiodo alcanzado: {len(df_numeros)} numeros generador antes de repetirse.")