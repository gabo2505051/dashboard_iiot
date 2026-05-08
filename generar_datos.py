"""
Generador de Datos Industriales - Dashboard IIoT (v2.0)
=======================================================
Genera un historial realista de operación diaria por equipo.
Incluye correlaciones lógicas:
- A más horas de operación, mayor consumo.
- Fallas (Estados críticos) aumentan el costo de mantenimiento.
- Equipos específicos tienen mayor tendencia a fallar (Bad Actors simulados).
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generar_dataset(filepath: str, anios: int = 2) -> None:
    np.random.seed(42)
    
    # Configuracion de equipos y areas
    catalogo = [
        {"Equipo": "Bomba-Centrifuga-01", "Area": "Bombeo"},
        {"Equipo": "Bomba-Centrifuga-02", "Area": "Bombeo"},
        {"Equipo": "Compresor-Aire-01", "Area": "Compresion"},
        {"Equipo": "Compresor-Aire-02", "Area": "Compresion"},
        {"Equipo": "Motor-Ventilador-A", "Area": "Ventilacion"},
        {"Equipo": "Motor-Ventilador-B", "Area": "Ventilacion"},
        {"Equipo": "Banda-Transportadora", "Area": "Produccion"},
        {"Equipo": "Mezcladora-Principal", "Area": "Produccion"},
        {"Equipo": "Intercambiador-Calor", "Area": "Termico"},
        {"Equipo": "Generador-Emergencia", "Area": "Electrica"}
    ]
    
    # Probabilidad base de falla por equipo
    prob_falla = {
        "Bomba-Centrifuga-01": 0.05,  # Bad actor
        "Bomba-Centrifuga-02": 0.02,
        "Compresor-Aire-01": 0.08,    # Bad actor severo
        "Compresor-Aire-02": 0.01,
        "Motor-Ventilador-A": 0.03,
        "Motor-Ventilador-B": 0.03,
        "Banda-Transportadora": 0.06, # Bad actor
        "Mezcladora-Principal": 0.02,
        "Intercambiador-Calor": 0.01,
        "Generador-Emergencia": 0.005
    }

    # Generar rango de fechas (ej: ultimos 2 anios hasta hoy)
    end_date = datetime(2025, 12, 31)
    start_date = end_date - timedelta(days=365 * anios)
    fechas = pd.date_range(start=start_date, end=end_date, freq='D')
    
    registros = []
    
    for fecha in fechas:
        # Simulacion de estacionalidad (mayor demanda en ciertos meses)
        factor_demanda = 1.0 + (0.2 * np.sin(fecha.month * np.pi / 6))
        
        for item in catalogo:
            equipo = item["Equipo"]
            area = item["Area"]
            
            # Horas de operacion (max 24)
            horas_base = np.random.normal(16, 4) * factor_demanda
            horas_op = np.clip(horas_base, 0, 24)
            
            # Consumo kWh = Horas * Factor de consumo del equipo + ruido
            consumo = horas_op * np.random.uniform(15, 30)
            
            # Determinar estado
            prob = prob_falla[equipo] * (horas_op / 16.0) # mas uso = mas riesgo
            rand_val = np.random.random()
            
            estado = "Operativo"
            costo = np.random.uniform(0, 20) # Costo operativo/insumos basicos
            
            if rand_val < prob:
                estado = "Parada Crítica"
                horas_op = np.clip(horas_op - np.random.uniform(4, 12), 0, 24)
                costo = np.random.uniform(1000, 5000) # Falla cara
            elif rand_val < (prob * 2.5):
                estado = "Falla Leve"
                horas_op = np.clip(horas_op - np.random.uniform(1, 3), 0, 24)
                costo = np.random.uniform(100, 500) # Ajuste menor
                
            registros.append({
                "Fecha": fecha.date(),
                "Area": area,
                "Equipo": equipo,
                "Horas_Operacion": round(horas_op, 1),
                "Consumo_kWh": round(consumo, 1),
                "Costo_Mantenimiento": round(costo, 2),
                "Estado": estado
            })
            
    df = pd.DataFrame(registros)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"[OK] Generados {len(df)} registros historicos en {filepath}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(script_dir, "data_industrial.csv")
    generar_dataset(ruta)
