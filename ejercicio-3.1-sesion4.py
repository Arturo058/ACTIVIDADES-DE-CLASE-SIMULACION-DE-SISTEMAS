"""
Módulo: Pruebas Estadísticas para Números Pseudoaleatorios (Unidad 4)
Asignatura: Simulación de Sistemas
Descripción: Evalúa uniformidad e independencia sobre una serie de n=100 números
             pseudoaleatorios U_i (generados mediante Algoritmo Congruencial Mixto
             con 5 decimales) fijando un nivel de confianza del 95% (alpha = 0.05).
"""

import math
from collections import Counter
import numpy as np
import pandas as pd
from scipy import stats


# ==============================================================================
# GENERADOR CONGRUENCIAL MIXTO (REUTILIZADO DE SESIÓN 2 PARA OBTENER LOS 100 U_i)
# ==============================================================================
def generar_serie_congruencial(X0: int = 27, a: int = 21, c: int = 43, m: int = 100000, n: int = 100) -> list[float]:
    """
    Genera una lista de 'n' números pseudoaleatorios U_i en (0,1) con 5 decimales
    usando la relación de recurrencia X_{i+1} = (a * X_i + c) mod m.
    """
    Xi = X0
    serie_u = []
    for _ in range(n):
        Xi = (a * Xi + c) % m
        ri = round(Xi / m, 5)
        serie_u.append(ri)
    return serie_u


# ==============================================================================
# 1. PRUEBA DE LOS PROMEDIOS (UNIFORMIDAD - TEST Z)
# ==============================================================================
def prueba_promedios(R: list[float], alpha: float = 0.05) -> dict:
    """
    Evalúa si la media muestral es estadísticamente igual a 0.5 (H0: mu = 0.5).
    """
    n = len(R)
    x_bar = np.mean(R)  # Media muestral observada

    # 1. Error estándar = 1 / sqrt(12 * n) y estadístico Z0
    error_estandar = 1.0 / math.sqrt(12 * n)
    Z0 = (x_bar - 0.5) / error_estandar

    # 2. Valor crítico bilateral Z_(alpha/2)
    Z_critico = stats.norm.ppf(1 - alpha / 2)

    # 3. Regla de decisión: |Z0| < Z_critico
    pasa_prueba = abs(Z0) < Z_critico

    return {
        'n': n,
        'Media_Muestral': x_bar,
        'Estadistico_Z0': Z0,
        'Valor_Critico_Z': Z_critico,
        'Pasa_Prueba': pasa_prueba
    }


# ==============================================================================
# 2. PRUEBA DE FRECUENCIAS (CHI-CUADRADA DE UNIFORMIDAD)
# ==============================================================================
def prueba_frecuencias_chi2(R: list[float], k: int = 10, alpha: float = 0.05) -> tuple[pd.DataFrame, dict]:
    """
    Divide [0, 1] en k=10 subintervalos de igual amplitud, compara frecuencias
    observadas vs esperadas y contrasta contra Chi^2_(alpha, k-1).
    """
    n = len(R)
    # 1. Definimos k=10 subintervalos en [0, 1] y contamos frecuencias observadas (O_i)
    limites = np.linspace(0.0, 1.0, k + 1)
    observados, _ = np.histogram(R, bins=limites)

    # 2. Frecuencia esperada uniforme: E_i = n / k = 100 / 10 = 10
    esperados = np.full(k, n / k)

    # 3. Estadístico Chi-cuadrada: Suma((O_i - E_i)^2 / E_i)
    chi_parcial = ((observados - esperados) ** 2) / esperados
    chi0_cuadrado = np.sum(chi_parcial)

    # 4. Valor crítico Chi^2 con gl = k - 1 = 9 grados de libertad
    gl = k - 1
    chi_critico = stats.chi2.ppf(1 - alpha, df=gl)
    pasa_prueba = chi0_cuadrado < chi_critico

    etiquetas = [f"[{limites[i]:.1f}, {limites[i+1]:.1f}{')' if i < k-1 else ']'}" for i in range(k)]
    df_freq = pd.DataFrame({
        'Intervalo': etiquetas,
        'Observada (O_i)': observados,
        'Esperada (E_i)': esperados,
        '(O_i - E_i)^2 / E_i': np.round(chi_parcial, 4)
    })

    resultados = {
        'grados_libertad': gl,
        'Chi0_Cuadrado': chi0_cuadrado,
        'Chi_Critico': chi_critico,
        'Pasa_Prueba': pasa_prueba
    }

    return df_freq, resultados


# ==============================================================================
# 3. PRUEBA DE KOLMOGOROV-SMIRNOV (UNIFORMIDAD CONTINUA)
# ==============================================================================
def prueba_kolmogorov_smirnov(R: list[float], alpha: float = 0.05) -> tuple[pd.DataFrame, dict]:
    """
    Calcula la distribución acumulada empírica F_n(x), los estadísticos D+ y D-,
    y los compara contra el valor crítico D_(alpha, n).
    """
    n = len(R)
    # 1. Ordenamos la muestra de menor a mayor
    R_sort = np.sort(R)

    registros = []
    d_mas_lista = []
    d_menos_lista = []

    # 2. Evaluamos F_n(x_i) = i/n y desviaciones D+ y D-
    for i in range(1, n + 1):
        fn_x = i / n
        fn_anterior = (i - 1) / n
        xi = R_sort[i - 1]

        d_mas = fn_x - xi
        d_menos = xi - fn_anterior

        d_mas_lista.append(d_mas)
        d_menos_lista.append(d_menos)

        registros.append({
            'i': i,
            'X_(i)_Ordenado': f"{xi:.5f}",
            'F_n(x) = i/n': f"{fn_x:.2f}",
            'D+ (i/n - X_i)': round(d_mas, 5),
            'D- (X_i - (i-1)/n)': round(d_menos, 5)
        })

    # 3. Estadístico D observado = max(D+, D-)
    D_mas_max = max(d_mas_lista)
    D_menos_max = max(d_menos_lista)
    D_observado = max(D_mas_max, D_menos_max)

    # 4. Valor crítico D_(0.05, 100) = 1.36 / sqrt(100) = 0.1360
    D_critico = 1.36 / math.sqrt(n)
    pasa_prueba = D_observado < D_critico

    resultados = {
        'n': n,
        'D_mas': D_mas_max,
        'D_menos': D_menos_max,
        'D_Observado': D_observado,
        'D_Critico': D_critico,
        'Pasa_Prueba': pasa_prueba
    }

    return pd.DataFrame(registros), resultados


# ==============================================================================
# 4. PRUEBA DEL POKER PARA 5 DÍGITOS (INDEPENDENCIA)
# ==============================================================================
def prueba_poker_5_digitos(R: list[float], alpha: float = 0.05) -> tuple[pd.DataFrame, dict]:
    """
    Clasifica las combinaciones de 5 dígitos decimales en las 7 manos de Poker
    y evalúa independencia mediante Chi-cuadrada (gl = 6).
    """
    n = len(R)
    conteo = {'TD': 0, '1P': 0, '2P': 0, 'T': 0, 'F': 0, 'P': 0, 'Q': 0}

    # 1. Clasificación de los 5 dígitos decimales de cada número U_i
    for r in R:
        d_str = f"{r:.5f}".split('.')[1][:5]
        patron = sorted(Counter(d_str).values(), reverse=True)

        if patron == [1, 1, 1, 1, 1]:
            conteo['TD'] += 1  # Todos diferentes
        elif patron == [2, 1, 1, 1]:
            conteo['1P'] += 1  # Un par
        elif patron == [2, 2, 1]:
            conteo['2P'] += 1  # Dos pares
        elif patron == [3, 1, 1]:
            conteo['T'] += 1   # Tercia
        elif patron == [3, 2]:
            conteo['F'] += 1   # Full
        elif patron == [4, 1]:
            conteo['P'] += 1   # Poker
        elif patron == [5]:
            conteo['Q'] += 1   # Quintilla

    categorias = ['TD', '1P', '2P', 'T', 'F', 'P', 'Q']
    nombres = [
        'Todos Diferentes (TD)', 'Un Par (1P)', 'Dos Pares (2P)',
        'Tercia (T)', 'Full (F)', 'Poker (P)', 'Quintilla (Q)'
    ]
    probabilidades = np.array([0.3024, 0.5040, 0.1080, 0.0720, 0.0090, 0.0045, 0.0001])

    O = np.array([conteo[cat] for cat in categorias])
    E = n * probabilidades

    # 2. Estadístico Chi0^2 y valor crítico con gl = 6
    chi_parcial = ((O - E) ** 2) / E
    chi0_cuadrado = np.sum(chi_parcial)
    gl = len(categorias) - 1
    chi_critico = stats.chi2.ppf(1 - alpha, df=gl)
    pasa_prueba = chi0_cuadrado < chi_critico

    df_poker = pd.DataFrame({
        'Categoría': nombres,
        'Prob_Teórica': probabilidades,
        'Observada (O_i)': O,
        'Esperada (E_i)': np.round(E, 4),
        '(O_i - E_i)^2 / E_i': np.round(chi_parcial, 4)
    })

    resultados = {
        'grados_libertad': gl,
        'Chi0_Cuadrado': chi0_cuadrado,
        'Chi_Critico': chi_critico,
        'Pasa_Prueba': pasa_prueba
    }

    return df_poker, resultados


# ==============================================================================
# BLOQUE PRINCIPAL DE EJECUCIÓN
# ==============================================================================
if __name__ == "__main__":
    # Serie explícita de 100 números pseudoaleatorios U_i (5 decimales)
    datos_U = [
        0.00610, 0.12853, 0.69956, 0.69119, 0.51542, 0.82425, 0.30968, 0.50371, 0.57834, 0.14557,
        0.05740, 0.20583, 0.32286, 0.78049, 0.39072, 0.20555, 0.31698, 0.65701, 0.79764, 0.75087,
        0.76870, 0.14313, 0.00616, 0.12979, 0.72602, 0.24685, 0.18428, 0.87031, 0.27694, 0.81617,
        0.14000, 0.94043, 0.74946, 0.73909, 0.52132, 0.94815, 0.91158, 0.14361, 0.01624, 0.34147,
        0.17130, 0.59773, 0.55276, 0.60839, 0.77662, 0.30945, 0.49888, 0.47691, 0.01554, 0.32677,
        0.86260, 0.11503, 0.41606, 0.73769, 0.49192, 0.33075, 0.94618, 0.87021, 0.27484, 0.77207,
        0.21390, 0.49233, 0.33936, 0.12699, 0.66722, 0.01205, 0.25348, 0.32351, 0.79414, 0.67737,
        0.22520, 0.72963, 0.32266, 0.77629, 0.30252, 0.35335, 0.42078, 0.83681, 0.57344, 0.04267,
        0.89650, 0.82693, 0.36596, 0.68559, 0.39782, 0.35465, 0.44808, 0.41011, 0.61274, 0.86797,
        0.22780, 0.78423, 0.46926, 0.85489, 0.95312, 0.01595, 0.33538, 0.04341, 0.91204, 0.15327
    ]
    ALPHA = 0.05

    print("=" * 75)
    print(f"EVALUACIÓN ESTADÍSTICA DE NÚMEROS PSEUDOALEATORIOS (n = {len(datos_U)}, alpha = {ALPHA})")
    print("=" * 75)

    # --- 1. PRUEBA DE PROMEDIOS ---
    res_prom = prueba_promedios(datos_U, alpha=ALPHA)
    print("\n1. PRUEBA DE LOS PROMEDIOS (H0: mu = 0.5)")
    print("-" * 75)
    print(f"Promedio muestral (x_bar)    : {res_prom['Media_Muestral']:.5f}")
    print(f"Estadístico calculado (Z0)   : {res_prom['Estadistico_Z0']:.4f}")
    print(f"Límite Crítico (Z_0.025)     : +- {res_prom['Valor_Critico_Z']:.4f}")
    print(f"DICTAMEN: {'APROBADO -> Se acepta H0 (mu = 0.5).' if res_prom['Pasa_Prueba'] else 'RECHAZADO -> Se rechaza H0.'}")

    # --- 2. PRUEBA DE FRECUENCIAS ---
    df_freq, res_freq = prueba_frecuencias_chi2(datos_U, k=10, alpha=ALPHA)
    print("\n2. PRUEBA DE FRECUENCIAS (CHI-CUADRADA, k = 10 subintervalos)")
    print("-" * 75)
    print(df_freq.to_string(index=False))
    print(f"\nEstadístico Chi0^2           : {res_freq['Chi0_Cuadrado']:.4f}")
    print(f"Valor Crítico Chi^2 (gl={res_freq['grados_libertad']})   : {res_freq['Chi_Critico']:.4f}")
    print(f"DICTAMEN: {'APROBADO -> Los datos siguen una distribución uniforme.' if res_freq['Pasa_Prueba'] else 'RECHAZADO -> No hay uniformidad.'}")

    # --- 3. PRUEBA DE KOLMOGOROV-SMIRNOV ---
    df_ks, res_ks = prueba_kolmogorov_smirnov(datos_U, alpha=ALPHA)
    print("\n3. PRUEBA DE KOLMOGOROV-SMIRNOV (F_n(x) vs Uniforme)")
    print("-" * 75)
    print(df_ks.head(10).to_string(index=False))
    print(f"... (Mostrando 10 de {res_ks['n']} registros ordenados)")
    print(f"\nDesviación máxima D+         : {res_ks['D_mas']:.5f}")
    print(f"Desviación máxima D-         : {res_ks['D_menos']:.5f}")
    print(f"Estadístico D observado      : {res_ks['D_Observado']:.5f}")
    print(f"Valor Crítico D_(0.05, 100)  : {res_ks['D_Critico']:.4f}")
    print(f"DICTAMEN: {'APROBADO -> Se acepta la uniformidad continua.' if res_ks['Pasa_Prueba'] else 'RECHAZADO -> Se rechaza uniformidad.'}")

    # --- 4. PRUEBA DEL POKER (5 DÍGITOS) ---
    df_poker, res_poker = prueba_poker_5_digitos(datos_U, alpha=ALPHA)
    print("\n4. PRUEBA DEL POKER (5 DÍGITOS - INDEPENDENCIA)")
    print("-" * 75)
    print(df_poker.to_string(index=False))
    print(f"\nEstadístico Chi0^2           : {res_poker['Chi0_Cuadrado']:.4f}")
    print(f"Valor Crítico Chi^2 (gl={res_poker['grados_libertad']})   : {res_poker['Chi_Critico']:.4f}")
    print(f"DICTAMEN: {'APROBADO -> Los números son independientes.' if res_poker['Pasa_Prueba'] else 'RECHAZADO -> Existen patrones de dependencia.'}")