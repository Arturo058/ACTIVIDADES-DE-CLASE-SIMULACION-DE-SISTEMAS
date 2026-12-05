"""
Módulo: Generación de Variables Aleatorias No-Uniformes (Unidad 5)
Asignatura: Simulación de Sistemas
Descripción: Implementación práctica de los métodos de Transformación Inversa,
             Aceptación-Rechazo y Composición utilizando pandas y numpy.
"""

import numpy as np
import pandas as pd


# ==============================================================================
# EJERCICIO 1: MÉTODO DE LA TRANSFORMACIÓN INVERSA (DISTRIBUCIÓN EXPONENCIAL)
# ==============================================================================
def generar_exponencial_inversa(n: int = 100, media: float = 5.0, semilla: int = 42) -> pd.DataFrame:
    """
    Genera 'n' tiempos de servicio con distribución exponencial usando X = -mu * ln(1 - U).

    Parámetros:
    -----------
    n : int -> Cantidad de variables a generar (por defecto 100).
    media : float -> Media de la distribución (mu = 1/lambda = 5 minutos).
    semilla : int -> Semilla para reproducibilidad de los números U(0,1).

    Retorna:
    --------
    pd.DataFrame -> Tabla con los números uniformes U_i y los tiempos generados X_i.
    """
    # 1. Fijamos la semilla y generamos los n números pseudoaleatorios U_i ~ U(0,1)
    np.random.seed(semilla)
    u_valores = np.random.uniform(0, 1, n)

    # 2. Calculamos lambda a partir de la media (mu = 1 / lambda -> lambda = 1 / mu)
    lambd = 1.0 / media

    # 3. Aplicamos la fórmula inversa derivada analíticamente: X = -ln(1 - U) / lambda
    tiempos_servicio = -np.log(1 - u_valores) / lambd

    # 4. Estructuramos los resultados en un DataFrame como en sesiones anteriores
    df_exp = pd.DataFrame({
        'Iteracion': range(1, n + 1),
        'U_i (0,1)': np.round(u_valores, 4),
        'Tiempo_Servicio_X (min)': np.round(tiempos_servicio, 4)
    })

    return df_exp


# ==============================================================================
# EJERCICIO 2: MÉTODO DE RECHAZO (DISTRIBUCIÓN TRIANGULAR EN [0, 1])
# ==============================================================================
def generar_triangular_rechazo(n_aceptados: int = 100, semilla: int = 10) -> tuple[pd.DataFrame, dict]:
    """
    Implementa el algoritmo de aceptación y rechazo para una distribución triangular
    en el intervalo [0, 1] con función de densidad f(x) = 2x.
    Se usa una envolvente uniforme g(x) = 1 en [0, 1] y cota superior M = 2.

    Parámetros:
    -----------
    n_aceptados : int -> Cantidad de valores válidos deseados.
    semilla : int -> Semilla aleatoria.

    Retorna:
    --------
    tuple -> (DataFrame con los valores aceptados, Diccionario con métricas de eficiencia)
    """
    np.random.seed(semilla)
    M = 2.0  # Valor máximo de f(x) = 2x en [0, 1]
    aceptados = []
    intentos_totales = 0
    rechazados = 0

    # Bucle hasta conseguir la cantidad de valores válidos solicitados
    while len(aceptados) < n_aceptados:
        intentos_totales += 1

        # 1. Generamos dos números uniformes independientes r1 (candidato) y r2 (filtro)
        r1 = np.random.uniform(0, 1)
        r2 = np.random.uniform(0, 1)

        # 2. Evaluamos la densidad objetivo f(x) = 2x y la envolvente g(x) = 1
        fx = 2 * r1
        gx = 1.0

        # 3. Condición de aceptación: r2 <= f(r1) / (M * g(r1))
        if r2 <= fx / (M * gx):
            aceptados.append({
                'Aceptado_Num': len(aceptados) + 1,
                'Intento_Global': intentos_totales,
                'r1_Candidato': round(r1, 4),
                'r2_Filtro': round(r2, 4),
                'X_Generado': round(r1, 4)
            })
        else:
            rechazados += 1

    # Calculamos las tasas de eficiencia (aceptados vs rechazados)
    tasa_aceptacion = (n_aceptados / intentos_totales) * 100
    tasa_rechazo = (rechazados / intentos_totales) * 100

    metricas = {
        'Intentos_Totales': intentos_totales,
        'Aceptados': n_aceptados,
        'Rechazados': rechazados,
        'Tasa_Aceptacion_%': tasa_aceptacion,
        'Tasa_Rechazo_%': tasa_rechazo
    }

    return pd.DataFrame(aceptados), metricas


# ==============================================================================
# EJERCICIO 3: MÉTODO DE COMPOSICIÓN (MEZCLA DE DOS DISTRIBUCIONES)
# ==============================================================================
def generar_variable_composicion(n: int = 100, p1: float = 0.7, semilla: int = 15) -> pd.DataFrame:
    """
    Genera una variable estocástica compuesta por dos distribuciones con probabilidades asociadas:
    - Con probabilidad p1 = 0.70: Tiempo de atención normal ~ Uniforme(2, 5) min.
    - Con probabilidad p2 = 0.30 (1 - p1): Tiempo de atención complejo ~ Exponencial(media=10) min.

    Parámetros:
    -----------
    n : int -> Número de simulaciones a generar.
    p1 : float -> Probabilidad asociada a la primera distribución (0 < p1 < 1).
    semilla : int -> Semilla aleatoria.

    Retorna:
    --------
    pd.DataFrame -> Tabla con el número selector, distribución elegida y valor generado.
    """
    np.random.seed(semilla)
    registros = []

    for i in range(1, n + 1):
        # 1. Generamos u1 para decidir qué sub-distribución se activa (selector de probabilidad)
        u1 = np.random.uniform(0, 1)
        # 2. Generamos u2 para calcular el valor dentro de la distribución elegida
        u2 = np.random.uniform(0, 1)

        if u1 <= p1:
            # Rama 1 (70% de probabilidad): Distribución Uniforme continua en [a=2, b=5]
            a, b = 2.0, 5.0
            x_val = a + (b - a) * u2
            tipo = "Dist. 1: Uniforme(2, 5)"
        else:
            # Rama 2 (30% de probabilidad): Distribución Exponencial con media = 10 min
            media_exp = 10.0
            x_val = -media_exp * np.log(1 - u2)
            tipo = "Dist. 2: Exponencial(mu=10)"

        registros.append({
            'Iteracion': i,
            'U1_Selector': round(u1, 4),
            'Distribucion_Elegida': tipo,
            'U2_Valor': round(u2, 4),
            'X_Compuesta': round(x_val, 4)
        })

    return pd.DataFrame(registros)


# ==============================================================================
# BLOQUE PRINCIPAL DE EJECUCIÓN
# ==============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("1. MÉTODO DE TRANSFORMACIÓN INVERSA (EXPONENCIAL, mu = 5 min)")
    print("=" * 70)
    df_ej1 = generar_exponencial_inversa(n=100, media=5.0)
    print(df_ej1.head(10).to_string(index=False))  # Mostramos los primeros 10 para no saturar consola
    print(f"... (Total generados: {len(df_ej1)} registros)")
    print(f"Media teórica esperada: 5.0000 min | Media muestral obtenida: {df_ej1['Tiempo_Servicio_X (min)'].mean():.4f} min\n")

    print("=" * 70)
    print("2. MÉTODO DE ACEPTACIÓN Y RECHAZO (TRIANGULAR f(x)=2x en [0,1])")
    print("=" * 70)
    df_ej2, stats_ej2 = generar_triangular_rechazo(n_aceptados=100)
    print(df_ej2.head(10).to_string(index=False))
    print("\n--- Resumen de Eficiencia ---")
    print(f"Total de intentos realizados : {stats_ej2['Intentos_Totales']}")
    print(f"Valores Aceptados            : {stats_ej2['Aceptados']} ({stats_ej2['Tasa_Aceptacion_%']:.2f}%)")
    print(f"Valores Rechazados           : {stats_ej2['Rechazados']} ({stats_ej2['Tasa_Rechazo_%']:.2f}%)\n")

    print("=" * 70)
    print("3. MÉTODO DE COMPOSICIÓN (70% UNIFORME vs 30% EXPONENCIAL)")
    print("=" * 70)
    df_ej3 = generar_variable_composicion(n=100, p1=0.70)
    print(df_ej3.head(10).to_string(index=False))
    print("\n--- Conteo por Sub-distribución ---")
    print(df_ej3['Distribucion_Elegida'].value_counts().to_string())