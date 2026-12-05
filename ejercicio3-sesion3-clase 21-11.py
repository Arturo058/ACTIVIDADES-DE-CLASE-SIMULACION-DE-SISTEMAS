"""
Modulo:PRUEBAS EESTADISTICAS PARA NUMEROS PSEUDOALEATORIOS
EJERCICIO 3: PRUEBA DE LOS PROMEDIOS  (PRUEBA DE UNFORMIDAD)
DESCRIPCION: EVALUA SI LA MEDIA DE UNA MUESTRA DE NUMEROS ES ESTADISTICAMENTE IGUAL A 0.5 CON UN NIVEL DE CONFIANZA DEL 95%
"""


import math
import statistics
def prueba_promedio (R: list, alpha: float = 0.05) -> dict:
    """
    realiza la pureba de los promedios (test Z) para verificar uniformidad

Parametros:
------------
R: list -> Lista de numeros pseudoaleatorios r_i en el intervalo (0,1)
alpha: float -> Nivel de significancia (por defecto 0.05 para 95%  de confianza)

RETORNA:
-----------
dict: -> Resultados cuantitativos y verecdictos de la hipotesis.
    """

    n = len(R) #Tamaño de la muestra de numeros
    r_bar = statistics.fmean(R) #media aritmetica observada en la muestra
#1. calculamos el estadistico de prueba
    error_estandar = 1 / math.sqrt(12 * n)
    Z0 = (r_bar - 0.5) / error_estandar

#2. obtendremos el valor critico de la distribucion normal estandar z_(alpha/2)
    Z_critico = statistics.NormalDist().inv_cdf(1 - alpha / 2)

#3. Regla de decision: si|Z0| <Z_critico, no se rechaza H0
    pasa_prueba = bool(abs(Z0) < Z_critico)

#Armams el diccionario de retorno
    resultados = {
       'n': n,
       'Media_muestral': r_bar,
       'Estadistico_Z0' : Z0,
       'Valor_Critico_Z' : Z_critico,
       'Pasa_Prueba' : pasa_prueba
}
    return resultados

#----Bloque principal ---
if __name__ == "__main__":
#Serie de numeros r_ia probar
    datos_r = [0.375, 0.750, 0.625, 0.000, 0.875, 0.250, 0.125, 0.500, 0.450, 0.550]

    res = prueba_promedio(datos_r, alpha=0.05)

    print("== PRUEBA DE PROMEDIOS (UNIFORMIDAD) ==")
    print(f"Cantidad de datos (n) : {res['n']}")
    print(f"Media observada (r_bar): {res['Media_muestral']: .4f}")
    print("--------------------------------------------------------")
    if res['Pasa_Prueba']:
        print("DICTAMEN: APROBADO -> La muestra tiene una media estadisticamente aceptable de 0.5" )
    else:
        print("DICTAMEN: RECHAZADO -> La muestra no cumple con la media de 0.5 esperada.")
        