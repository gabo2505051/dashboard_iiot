# 🏭 Dashboard Interactivo de Datos Industriales

![Status](https://img.shields.io/badge/Status-v2.0_Profesional-success)
![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit)
![Tests](https://img.shields.io/badge/Tests-6_Passing-brightgreen)

> 🌐 **Idioma / Language:** Estás leyendo la versión en Español. | [Read in English → README.md](README.md)

Este proyecto es la capa de visualización (Frontend) del ecosistema IIoT. Es una plataforma web interactiva construida con Streamlit y Plotly que permite a gerentes y operadores explorar los datos de mantenimiento y operación en tiempo real.

---

## 🎯 Problema que Resuelve

Tener datos aislados en bases de datos o Excels impide la toma de decisiones ágiles. Este dashboard democratiza la información mediante:
- **Visualización en Tiempo Real:** Gráficos de tendencias energéticas y distribución de costos.
- **Filtros Dinámicos:** Exploración de datos por fecha, área, equipo y estado operativo.
- **KPIs de Ingeniería:** Cálculo al vuelo del **MTBF (Tiempo Medio Entre Fallas)**, Costos de Mantenimiento y Paradas Críticas.
- **Exportación:** Capacidad de descargar la vista actual de datos filtrados en CSV para análisis externo.

## 🚀 Novedades de la Versión 2.0 (Mejoras 5 Estrellas)

- **Arquitectura MVC:** Separación total de la lógica de datos (`data_engine.py`) de la interfaz (`app.py`).
- **Simulador Realista:** El generador de datos ahora incluye correlaciones matemáticas reales (más horas de uso = mayor probabilidad de falla).
- **Métricas Avanzadas:** Integración del cálculo de MTBF estimado.
- **Suite de Pruebas:** Pruebas unitarias con `pytest` para garantizar la precisión de los cálculos del motor.
- **Exportación de Datos:** Nuevo botón para descargar el subset de datos filtrados.
- **UI Glassmorphism:** Diseño optimizado para *Dark Mode* con gráficos de Plotly transparentes.

## 🛠️ Stack Tecnológico

| Herramienta   | Uso                                            |
|---------------|------------------------------------------------|
| **Streamlit** | Framework para el desarrollo de la Web App     |
| **Pandas**    | Procesamiento y filtrado del DataEngine        |
| **Plotly**    | Visualizaciones interactivas (Dark Theme)      |
| **Pytest**    | Validaciones de integridad del motor de datos  |

## 📁 Estructura del Proyecto

```
dash_data/
├── tests/                      # Suite de pruebas unitarias
│   └── test_dashboard.py       # 6 tests del motor de datos
├── app.py                      # Interfaz de usuario (Streamlit)
├── data_engine.py              # Backend lógico (IndustrialDataManager)
├── generar_datos.py            # Simulador realista de historiales
├── data_industrial.csv         # Dataset de prueba (2 años de operación)
├── requirements.txt            # Dependencias
├── PROYECTO_4_PLAN.md          # Planificación
└── README.md
```

## ⚙️ Instalación y Uso

1. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generar un nuevo dataset (opcional):**
   ```bash
   # Genera un historial de 2 años con correlaciones reales
   python generar_datos.py
   ```

3. **Lanzar el Dashboard:**
   ```bash
   streamlit run app.py
   ```

## 🧪 Pruebas Unitarias

```bash
pytest tests/ -v
```

---
**Autor:** Gabriel Castro - Especialista en Automatización e IIoT.
