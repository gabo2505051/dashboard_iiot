"""
Tests Unitarios - Dashboard de Datos Industriales
=================================================
Proyecto 4 - Portafolio IIoT
"""

import os
import sys
import pytest
import pandas as pd
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_engine import IndustrialDataManager

@pytest.fixture
def csv_prueba(tmp_path) -> str:
    """Crea un CSV simulado para las pruebas."""
    data = {
        'Fecha': ['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04'],
        'Area': ['Bombeo', 'Produccion', 'Bombeo', 'Termico'],
        'Equipo': ['Bomba-A', 'Banda-B', 'Bomba-A', 'Intercambiador-C'],
        'Horas_Operacion': [20.0, 15.0, 5.0, 24.0],
        'Consumo_kWh': [200.0, 150.0, 50.0, 240.0],
        'Costo_Mantenimiento': [10.0, 500.0, 2000.0, 5.0],
        'Estado': ['Operativo', 'Falla Leve', 'Parada Crítica', 'Operativo']
    }
    df = pd.DataFrame(data)
    ruta = tmp_path / "test_data.csv"
    df.to_csv(ruta, index=False)
    return str(ruta)

@pytest.fixture
def motor(csv_prueba) -> IndustrialDataManager:
    return IndustrialDataManager(csv_prueba)

class TestMotorDatos:

    def test_carga_datos(self, motor: IndustrialDataManager) -> None:
        assert motor.current_data is not None
        assert len(motor.current_data) == 4

    def test_get_filter_options(self, motor: IndustrialDataManager) -> None:
        ops = motor.get_filter_options()
        assert "Bombeo" in ops["areas"]
        assert "Parada Crítica" in ops["estados"]

    def test_filtrado_en_cascada(self, motor: IndustrialDataManager) -> None:
        # Filtrar solo el area de Bombeo
        df_filtrado = motor.apply_filters(
            datetime(2025, 1, 1).date(),
            datetime(2025, 1, 4).date(),
            areas=["Bombeo"],
            equipos=["Bomba-A", "Banda-B", "Intercambiador-C"],
            estados=['Operativo', 'Falla Leve', 'Parada Crítica']
        )
        assert len(df_filtrado) == 2
        assert all(df_filtrado['Area'] == 'Bombeo')

    def test_kpis_calculation(self, motor: IndustrialDataManager) -> None:
        kpis = motor.get_kpis()
        assert kpis['costo'] == 2515.0  # Suma de costos
        assert kpis['horas'] == 64.0    # Suma de horas
        assert kpis['paradas_criticas'] == 1
        assert kpis['mtbf_estimado'] == 64.0  # 64 / 1

    def test_trend_data(self, motor: IndustrialDataManager) -> None:
        trend = motor.get_trend_data()
        assert len(trend) == 4 # 4 fechas unicas
        assert 'Consumo_kWh' in trend.columns

    def test_state_distribution(self, motor: IndustrialDataManager) -> None:
        dist = motor.get_state_distribution()
        assert len(dist) == 3 # Operativo, Falla Leve, Parada Critica
        # Operativo debe tener count=2
        assert dist.loc[dist['Estado'] == 'Operativo', 'count'].values[0] == 2
