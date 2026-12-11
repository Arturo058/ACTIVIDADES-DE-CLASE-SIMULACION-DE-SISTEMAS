"""
Módulo: Intervalos de Confianza en Simulación (Unidad 6)
Asignatura: Simulación de Sistemas
Descripción: Simula 10 réplicas independientes de una línea de espera (ventanilla),
             calcula la media muestral (Y_barra), la varianza (S^2) y construye un
             intervalo de confianza del 95% utilizando la distribución t de Student.
"""

import math
import numpy as np
import pandas as pd
from scipy import stats


def simular_replica_colas(num_clientes: int = 60, tasa_llegada: float = 0.25, tasa_servicio: float = 0.35, semilla: int = 1) -> float:
    """
    Simula una corrida independiente de una ventanilla (eventos discretos)
    y devuelve el tiempo promedio de espera en fila.
    """
    np.random.seed(semilla)

    # 1. Generamos tiempos entre llegadas y tiempos de servicio exponenciales
    tiempos_entre_llegadas = -np.log(1 - np.random.uniform(0, 1, num_clientes)) / tasa_llegada
    tiempos_servicio = -np.log(1 - np.random.uniform(0, 1, num_clientes)) / tasa_servicio

    t_llegada_actual = 0.0
    t_caja_libre = 0.0
    tiempos_espera = []

    # 2. Procesamos cliente por cliente
    for entre_llegada, duracion in zip(tiempos_entre_llegadas, tiempos_servicio):
        t_llegada_actual += entre_llegada
        inicio_atencion = max(t_llegada_actual, t_caja_libre)
        espera_fila = inicio_atencion - t_llegada_actual
        salida = inicio_atencion + duracion

        tiempos_espera.append(espera_fila)
        t_caja_libre = salida

    return float(np.mean(tiempos_espera))


def calcular_intervalo_confianza_t(replicas_y: list[float], alpha: float = 0.05) -> tuple[pd.DataFrame, dict]:
    """
    Calcula Y_barra, S^2, S y el intervalo de confianza del (1 - alpha)*100%
    con la fórmula: Y_barra +- t_(alpha/2, n-1) * (S / sqrt(n))
    """
    n = len(replicas_y)
    gl = n - 1  # Grados de libertad (10 - 1 = 9)

    # 1. Media muestral (Y_barra)
    y_barra = np.mean(replicas_y)

    # 2. Varianza muestral (S^2) y desviación estándar (S)
    s_cuadrada = np.var(replicas_y, ddof=1)
    s = math.sqrt(s_cuadrada)

    # 3. Valor crítico de la tabla t de Student: t_(alpha/2, n-1)
    t_critico = stats.t.ppf(1 - alpha / 2, df=gl)

    # 4. Margen de error y límites del intervalo
    margen_error = t_critico * (s / math.sqrt(n))
    limite_inferior = y_barra - margen_error
    limite_superior = y_barra + margen_error

    df_replicas = pd.DataFrame({
        'Replica (j)': range(1, n + 1),
        'Espera_Promedio_Yj (min)': np.round(replicas_y, 4),
        '(Yj - Y_barra)^2': np.round([(y - y_barra) ** 2 for y in replicas_y], 4)
    })

    resultados = {
        'n': n,
        'grados_libertad': gl,
        'Media_Muestral_Y': y_barra,
        'Varianza_S2': s_cuadrada,
        'Desviacion_S': s,
        't_Critico': t_critico,
        'Margen_Error': margen_error,
        'Limite_Inferior': limite_inferior,
        'Limite_Superior': limite_superior
    }

    return df_replicas, resultados


# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    print("=" * 75)
    print("INTERVALO DE CONFIANZA DEL 95% (10 RÉPLICAS INDEPENDIENTES - t STUDENT)")
    print("=" * 75)

    # Ejecutamos 10 réplicas independientes cambiando la semilla en cada corrida
    promedios_replicas = [
        simular_replica_colas(num_clientes=60, tasa_llegada=0.25, tasa_servicio=0.35, semilla=100 + j)
        for j in range(1, 11)
    ]

    df_rep, res_ic = calcular_intervalo_confianza_t(promedios_replicas, alpha=0.05)
    print(df_rep.to_string(index=False))

    print("\n--- Resultados Estadísticos e Intervalo de Confianza ---")
    print(f"Número de réplicas (n)               : {res_ic['n']} (gl = {res_ic['grados_libertad']})")
    print(f"Media Muestral (Y_barra)             : {res_ic['Media_Muestral_Y']:.4f} min")
    print(f"Varianza Muestral (S^2)              : {res_ic['Varianza_S2']:.4f}")
    print(f"Desviación Estándar (S)              : {res_ic['Desviacion_S']:.4f} min")
    print(f"Valor Crítico t_(0.025, 9)           : {res_ic['t_Critico']:.4f}")
    print(f"Margen de Error (+-)                 : {res_ic['Margen_Error']:.4f} min")
    print("-" * 75)
    print(f"INTERVALO DE CONFIANZA (95%)         : [{res_ic['Limite_Inferior']:.4f} min , {res_ic['Limite_Superior']:.4f} min]")