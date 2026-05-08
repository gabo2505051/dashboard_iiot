import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Industrial Plant Dashboard", layout="wide")

# Simulacion de inyeccion Tailwind CSS
st.markdown("""
<style>
    .metric-card {
        background-color: #1e293b;
        border-radius: 0.5rem;
        padding: 1.5rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("🏭 Plant Monitoring System")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="metric-card"><h2>OEE</h2><h1>85.4%</h1></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><h2>Production</h2><h1>1,240 Units</h1></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="metric-card"><h2>Active Alarms</h2><h1 style="color:#ef4444;">3</h1></div>', unsafe_allow_html=True)

st.subheader("Live Sensor Data")
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['Temperature', 'Pressure', 'Vibration'])
st.line_chart(chart_data)
