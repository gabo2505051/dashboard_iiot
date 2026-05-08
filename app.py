"""
Dashboard Interactivo de Datos Industriales - v2.0
===================================================
Frontend en Streamlit. Conecta con el Motor de Datos (IndustrialDataManager)
para presentar visualizaciones profesionales, KPIs de ingenieria (MTBF) y 
exportacion de datos.
"""

import streamlit as st
import plotly.express as px
import os
from data_engine import IndustrialDataManager

# =========================================================
# CONFIGURACION DE LA PAGINA
# =========================================================
st.set_page_config(
    page_title="Industrial Dashboard IIoT",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo personalizado (Glassmorphism para Dark Mode)
st.markdown("""
    <style>
    div[data-testid="stMetric"] {
        background-color: rgba(41, 128, 185, 0.15);
        border-left: 5px solid #3498db;
        padding: 15px 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    [data-testid="stMetricLabel"] {
        font-weight: bold;
        color: #bdc3c7;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    [data-testid="stMetricValue"] {
        color: #ecf0f1;
        font-size: 28px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# =========================================================
# INICIALIZACION DEL MOTOR DE DATOS (Caché)
# =========================================================
@st.cache_resource
def get_data_engine():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_csv = os.path.join(script_dir, "data_industrial.csv")
    return IndustrialDataManager(ruta_csv)

try:
    engine = get_data_engine()
except Exception as e:
    st.error(f"Error cargando el motor de datos: {e}")
    st.stop()

# =========================================================
# SIDEBAR - FILTROS EN CASCADA
# =========================================================
st.sidebar.header("🎛️ Panel de Control")
st.sidebar.markdown("---")

ops = engine.get_filter_options()

date_range = st.sidebar.date_input(
    "1. Rango de Fechas",
    value=(ops["min_date"], ops["max_date"]),
    min_value=ops["min_date"],
    max_value=ops["max_date"]
)

selected_areas = st.sidebar.multiselect("2. Filtrar por Área", options=ops["areas"], default=ops["areas"])
selected_equipos = st.sidebar.multiselect("3. Filtrar por Equipo", options=ops["equipos"], default=ops["equipos"])
selected_estados = st.sidebar.multiselect("4. Filtrar por Estado", options=ops["estados"], default=ops["estados"])

st.sidebar.markdown("---")

# =========================================================
# APLICAR FILTROS AL MOTOR
# =========================================================
if len(date_range) == 2:
    engine.apply_filters(date_range[0], date_range[1], selected_areas, selected_equipos, selected_estados)
else:
    st.warning("Selecciona una fecha de inicio y de fin validas.")
    st.stop()

kpis = engine.get_kpis()
df_current = engine.current_data

# =========================================================
# PAGINA PRINCIPAL
# =========================================================
st.title("🏭 Dashboard de Control IIoT")
st.markdown(f"Análisis de **{len(df_current):,}** registros operacionales. Los datos han sido correlacionados utilizando simulaciones de desgaste físico real.")

# --- FILA 1: KPIs ---
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Costo Mantenimiento", f"${kpis['costo']:,.0f}")
col2.metric("MTBF Global", f"{kpis['mtbf_estimado']:,.1f} hrs", help="Tiempo Medio Entre Fallas Críticas")
col3.metric("Horas Operativas", f"{kpis['horas']:,.0f} h")
col4.metric("Consumo Prom.", f"{kpis['consumo_avg']:.1f} kWh")
col5.metric("Paradas Críticas", f"{kpis['paradas_criticas']}", delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

# --- FILA 2: Graficos Principales ---
c1, c2 = st.columns([3, 2])

with c1:
    st.subheader("📈 Evolución de Consumo Energético")
    df_trend = engine.get_trend_data()
    if not df_trend.empty:
        fig_trend = px.line(df_trend, x='Fecha', y='Consumo_kWh', 
                            template="plotly_dark", 
                            color_discrete_sequence=['#3498db'])
        fig_trend.update_layout(margin=dict(l=0, r=0, t=30, b=0), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    st.subheader("🏗️ Costo de Mantenimiento por Área")
    df_area = engine.get_cost_by_area()
    if not df_area.empty:
        fig_bar = px.bar(df_area, x='Area', y='Costo_Mantenimiento', 
                         color='Area', 
                         template="plotly_dark",
                         text_auto='.2s')
        fig_bar.update_layout(showlegend=False, margin=dict(l=0, r=0, t=30, b=0), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_bar, use_container_width=True)

# --- FILA 3: Distribucion y Tabla ---
c3, c4 = st.columns([1, 2])

with c3:
    st.subheader("🔄 Distribución de Estados")
    df_state = engine.get_state_distribution()
    if not df_state.empty:
        # Paleta semantica: Operativo(Verde), Leve(Amarillo), Critica(Rojo)
        color_map = {"Operativo": "#2ecc71", "Falla Leve": "#f1c40f", "Parada Crítica": "#e74c3c"}
        fig_pie = px.pie(df_state, values='count', names='Estado', 
                         hole=0.45, 
                         color_discrete_map=color_map,
                         template="plotly_dark")
        fig_pie.update_layout(margin=dict(l=0, r=0, t=30, b=0), paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_pie, use_container_width=True)

with c4:
    header_col, btn_col = st.columns([3, 1])
    header_col.subheader("📋 Datos Operativos Filtrados")
    
    # Exportacion CSV (Novedad v2.0)
    csv = df_current.to_csv(index=False).encode('utf-8')
    btn_col.download_button(
        label="📥 Descargar CSV",
        data=csv,
        file_name='reporte_operativo_iiot.csv',
        mime='text/csv',
    )
    
    st.dataframe(df_current.sort_values('Fecha', ascending=False), height=300, use_container_width=True)

# Footer
st.sidebar.markdown("---")
st.sidebar.info("v2.0 | Desarrollado por Gabriel Castro | Portafolio IIoT")
