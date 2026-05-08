"""
Motor de Datos (Data Engine) - Dashboard IIoT
==============================================
Clase gestora encargada del procesamiento ETL y calculo de KPIs.
Desacopla la logica de negocio de la interfaz de Streamlit.
"""

import pandas as pd
import numpy as np
import logging
import os
from typing import Optional, Tuple

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

class IndustrialDataManager:
    def __init__(self, filepath: str) -> None:
        self.filepath = filepath
        self._df_raw: Optional[pd.DataFrame] = None
        self._df_filtered: Optional[pd.DataFrame] = None
        self.load_data()

    def load_data(self) -> pd.DataFrame:
        """Carga y parsea el CSV principal."""
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"Archivo de datos no encontrado: {self.filepath}")
        
        self._df_raw = pd.read_csv(self.filepath)
        self._df_raw['Fecha'] = pd.to_datetime(self._df_raw['Fecha'])
        self._df_filtered = self._df_raw.copy()
        logger.info(f"Datos cargados: {len(self._df_raw)} registros.")
        return self._df_raw

    def get_filter_options(self) -> dict:
        """Retorna las listas de opciones unicas para los selectores de la UI."""
        if self._df_raw is None: return {}
        return {
            "min_date": self._df_raw['Fecha'].min().date(),
            "max_date": self._df_raw['Fecha'].max().date(),
            "areas": sorted(self._df_raw['Area'].unique().tolist()),
            "equipos": sorted(self._df_raw['Equipo'].unique().tolist()),
            "estados": sorted(self._df_raw['Estado'].unique().tolist())
        }

    def apply_filters(self, start_date, end_date, areas: list, equipos: list, estados: list) -> pd.DataFrame:
        """Aplica multiples filtros en cascada sobre los datos en crudo."""
        mask = (
            (self._df_raw['Fecha'].dt.date >= start_date) & 
            (self._df_raw['Fecha'].dt.date <= end_date) &
            (self._df_raw['Area'].isin(areas)) &
            (self._df_raw['Equipo'].isin(equipos)) &
            (self._df_raw['Estado'].isin(estados))
        )
        self._df_filtered = self._df_raw.loc[mask].copy()
        return self._df_filtered

    def get_kpis(self) -> dict:
        """Calcula los indicadores clave (KPIs) del subset filtrado."""
        df = self._df_filtered
        if df is None or df.empty:
            return {"costo": 0, "consumo_avg": 0, "horas": 0, "paradas_criticas": 0, "mtbf_estimado": 0}

        costo = df['Costo_Mantenimiento'].sum()
        consumo_avg = df['Consumo_kWh'].mean()
        horas = df['Horas_Operacion'].sum()
        paradas = len(df[df['Estado'] == 'Parada Crítica'])
        
        # MTBF Estimado (Horas totales operativas / Total de paradas criticas)
        mtbf = (horas / paradas) if paradas > 0 else horas

        return {
            "costo": costo,
            "consumo_avg": consumo_avg,
            "horas": horas,
            "paradas_criticas": paradas,
            "mtbf_estimado": mtbf
        }

    def get_trend_data(self) -> pd.DataFrame:
        """Agrupa el consumo mensual o diario dependiendo del rango para el grafico de tendencia."""
        if self._df_filtered is None or self._df_filtered.empty: return pd.DataFrame()
        return self._df_filtered.groupby('Fecha')['Consumo_kWh'].sum().reset_index()

    def get_cost_by_area(self) -> pd.DataFrame:
        """Agrupa costos de mantenimiento por area operativa."""
        if self._df_filtered is None or self._df_filtered.empty: return pd.DataFrame()
        return self._df_filtered.groupby('Area')['Costo_Mantenimiento'].sum().sort_values(ascending=False).reset_index()

    def get_state_distribution(self) -> pd.DataFrame:
        """Cuenta la frecuencia de cada estado."""
        if self._df_filtered is None or self._df_filtered.empty: return pd.DataFrame()
        return self._df_filtered['Estado'].value_counts().reset_index()

    @property
    def current_data(self) -> pd.DataFrame:
        """Retorna el DataFrame actualmente filtrado."""
        return self._df_filtered if self._df_filtered is not None else pd.DataFrame()
