"""
Módulo: Periodo de Transición y Estado Estable (Unidad 6)
Asignatura: Simulación de Sistemas
Descripción: Genera un gráfico conceptual que diferencia el periodo transitorio
             (warm-up period) del estado estable (steady-state), ilustrando el
             método de truncamiento para eliminar el sesgo inicial.
"""

import numpy as np
import matplotlib.pyplot as plt


def graficar_transicion_y_estado_estable():
    """
    Construye y muestra la gráfica comparativa entre la etapa de calentamiento
    (sesgo inicial) y la etapa estable de una simulación.
    """
    # 1. Generamos una curva representativa del promedio acumulado en una fila
    t = np.linspace(0, 200, 400)
    mu_estable = 6.5
    np.random.seed(7)
    ruido = np.random.normal(0, 0.18, size=len(t)) * np.exp(-t / 120)

    # El sistema arranca vacío en t=0 y va subiendo hasta estabilizarse en mu_estable
    w_t = mu_estable * (1 - np.exp(-t / 22)) + ruido
    w_t[0] = 0.0

    t_truncamiento = 65  # Punto T0 donde termina el calentamiento

    plt.figure(figsize=(10, 5.5))

    # 2. Sombreamos las dos etapas para diferenciarlas visualmente
    plt.axvspan(0, t_truncamiento, color='#ffcccc', alpha=0.45, label='Periodo Transitorio (Warm-up / Sesgo Inicial)')
    plt.axvspan(t_truncamiento, 200, color='#ccffcc', alpha=0.40, label='Estado Estable (Steady-State / Datos Válidos)')

    # 3. Dibujamos la curva del sistema, la media real y la línea de corte T0
    plt.plot(t, w_t, color='#1f77b4', linewidth=2.2, label='Tiempo de espera promedio observado W(t)')
    plt.axhline(mu_estable, color='#2ca02c', linestyle='--', linewidth=1.8, label=f'Media real en estado estable (μ = {mu_estable} min)')
    plt.axvline(t_truncamiento, color='#d62728', linestyle='-.', linewidth=2, label=f'Punto de Truncamiento (T₀ = {t_truncamiento})')

    # 4. Etiquetas explicativas dentro del gráfico
    plt.annotate(
        'SESGO INICIAL\n(Sistema arranca vacío,\nvalores subestimados)',
        xy=(22, 3.8), xytext=(12, 1.3),
        arrowprops=dict(arrowstyle='->', color='#b30000', lw=1.5),
        fontsize=9.5, fontweight='bold', color='#800000',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#b30000', alpha=0.9)
    )

    plt.annotate(
        'MÉTODO DE TRUNCAMIENTO:\nSe descartan los datos de [0, T₀]\ny solo se promedia de T₀ en adelante',
        xy=(t_truncamiento, 6.1), xytext=(82, 3.2),
        arrowprops=dict(arrowstyle='->', color='#333333', lw=1.5),
        fontsize=9.5, fontweight='bold', color='#1a1a1a',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='#ffffcc', edgecolor='#666666', alpha=0.95)
    )

    plt.title('Comportamiento de una Simulación: Periodo de Transición vs. Estado Estable', fontsize=12, fontweight='bold')
    plt.xlabel('Tiempo de Simulación / Número de Clientes (t)', fontsize=10.5)
    plt.ylabel('Medida de Desempeño: Espera en Fila (min)', fontsize=10.5)
    plt.xlim(0, 200)
    plt.ylim(0, 8.0)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='lower right', fontsize=8.8)
    plt.tight_layout()
    plt.show()


# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    print("=" * 75)
    print("GRÁFICO CONCEPTUAL: PERIODO DE TRANSICIÓN Y ESTADO ESTABLE")
    print("=" * 75)
    print("Mostrando gráfica explicativa...")
    graficar_transicion_y_estado_estable()