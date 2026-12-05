"""
Modulo: simulacion de sistemas de eventos discretos
Ejercicio 1: Simulacion de lineas de espera (teoria de colas)
Descripcion: este scrip simula el comportamiento de una caja registradora o ventanilla
"""

import pandas as pd

def simular_caja(llegadas: list, servicios: list) -> pd.DataFrame:
    """
    Simula la atencion de clientes en un servidor unico
    Parametros:
    ------------
    Llegadas: list
        Lista con minutos en los que llega cada cliente
        Servicios: list
         lista con la duracion (en minutos) del servicio de cada cliente

         Retornoa:
         -----
         pd.DataFrame
           Tabla detallada con los tiempos de inicio, espera, salidad y pertenencia de cada cliente
    """

    # inicializamos listas vacias para almacenar los resultados de cada cliente
    t_inicio = []   # minuto exacto en que la caja empieza a atender al cliente
    t_espera = []   # tiempo en que el cliente pasa esperando en la fila (en minutos)
    t_salida = []   # Minuto exacto en que el cliente termina su atencion y se va
    t_sistema = []  # tiempo total que el cliente pasa en la tienda (espera + servicio)

    # variable para rastrear cuando quedaria desocupada la caja registradora
    t_caja_libre = 0

    # recorremos cada cliente segun su orden de llegada
    for i in range(len(llegadas)):
        arr = llegadas[i] # tiempo de llagada del cliente i
        dur = servicios[i] # tiempo de servicio requerido por el cliente i
        # el cliente entra a caja en su hora de llegada = cuando la caja se desocupe (lo que ocurra al ultimo)
        inicio = max(arr, t_caja_libre)

        # el tiempo de espera es la diferencia entre cuando entra a caja y cuando llego
        espera = inicio - arr

        # El minuto de salida es cuando inicia la atencion mas la duracion del servicio
        salida = inicio  + dur

        # el tiempo total en el sistema es desde que lega hasta que se va
        sistema = salida - arr

        # guardamos los resultados calculados en nuestras listas
        t_inicio.append(inicio)
        t_espera.append(espera)
        t_salida.append(salida)
        t_sistema.append(sistema)

        # actualizamos la disponibilidad de la caja para el siguiente cliente
        t_caja_libre = salida
        
    # construimos un dataframe de Pnadas para organizar la informacion en formato de tabla
    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1), # ID del cliente (1,2,3 ...)
        'T_llegada' : llegadas, # hora de llegada del cliente
        'T_servicio' : servicios, # tiempo requerido de atencion
        'T_inicio' : t_inicio, # hora en que inicio la atencion
        'T_espera_Fila' : t_espera, # minutos perdidos en la fila
        'T_salida' : t_salida, # hora que salio
        'T_sistema' : t_sistema # estancia total en el negocio
    })

    return df

# --- Bloque principal de ejecucion ---
if __name__ == "__main__":
    # datos de entrada del problema (minutos de llegada y duracion de atencion)
    tiempos_llegada = [0, 2, 4, 5, 7]
    tiempos_servicio = [3, 2, 1, 4, 2]

    # Ejecutamos la simulacion
    df_resultados = simular_caja(tiempos_llegada, tiempos_servicio)

    # mostramos la tabla completa en la consola
    print("=== Resultados de la simulacion de colas===")
    print(df_resultados.to_string(index=False))

    # calculamos e imprimimos los indicadores de desempeño principales (KPIs)
    promedio_espera = df_resultados['T_espera_Fila'].mean()
    promedio_sistema = df_resultados['T_sistema'].mean()

    print(f"\n== Resumen de indicadores de desempeño ===")
    print(f"Tiempo promedio de espera en fila : {promedio_espera:.2f} minutos")
    print(f"Tiempo promedio en el sistema (espera + servici): {promedio_sistema:.2f} minutos")




    