# Proyecto 4: Dashboard Interactivo de Datos Industriales - Plan de Desarrollo

## 1. Interpretación del Problema
La visibilidad en tiempo real es el pilar de la industria 4.0. Tener datos en archivos Excel no es suficiente; se necesita una herramienta que permita a los operadores y gerentes "conversar" con los datos mediante filtros y visualizaciones dinámicas. Este dashboard democratiza el acceso a la información de planta.

## 2. Componentes del Dashboard
*   **Métricas de Impacto (KPI Cards):** 4 tarjetas con glassmorphism mostrando Costo Total de Mantenimiento, Consumo Promedio (kWh), Horas Totales de Operación y Paradas Críticas.
*   **Análisis de Tendencias:** Gráfico de líneas (Plotly) del consumo energético agrupado por fecha con template `plotly_white`.
*   **Comparativa por Área:** Gráfico de barras del costo de mantenimiento por área operativa con labels automáticos.
*   **Distribución de Estados:** Gráfico donut (`hole=0.4`) para visualizar la proporción de estados (Operativo / Falla Leve / Parada Crítica).
*   **Exploración de Datos:** Tabla interactiva `st.dataframe` con scroll y ordenamiento por fecha descendente.

## 3. Stack Tecnológico
*   **Streamlit:** Framework principal para la app web. Usa `st.cache_data` para caché de datos, `layout="wide"` para pantalla completa.
*   **Plotly Express:** Gráficos interactivos con zoom, hover y filtros nativos. También se importa `plotly.graph_objects` (disponible para gráficos avanzados futuros).
*   **CSS Custom (Glassmorphism):** Estilos inyectados con `st.markdown(unsafe_allow_html=True)` para contenedores de métricas con fondo translúcido, bordes suaves y sombras.

## 4. Filtros Interactivos (Sidebar)
El sidebar `🎛️ Panel de Control` tiene 4 filtros que se aplican en cascada:

| Filtro | Componente Streamlit | Default |
|--------|---------------------|---------|
| Rango de Fechas | `st.sidebar.date_input` | Rango completo del dataset |
| Área | `st.sidebar.multiselect` | Todas las áreas |
| Equipo | `st.sidebar.multiselect` | Todos los equipos |
| Estado | `st.sidebar.multiselect` | Todos los estados |

## 5. Columnas del Dataset

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `Fecha` | `datetime` | Fecha del registro |
| `Area` | `str` | Área operativa (Producción, Mantenimiento, Logística, Calidad, Seguridad) |
| `Equipo` | `str` | Tipo de equipo (Motor AC, Bomba Hidráulica, Cinta Transportadora, Compresor, Ventilador Industrial) |
| `Consumo_kWh` | `float` | Consumo energético (10-500 kWh, distribución uniforme) |
| `Horas_Operacion` | `float` | Horas operativas del día (1-24) |
| `Costo_Mantenimiento` | `float` | Costo de mantenimiento ($50-$2000) |
| `Estado` | `str` | Estado del equipo (80% Operativo, 15% Falla Leve, 5% Parada Crítica) |

⚠️ **Nota:** Los datos actuales (`generar_datos.py`) usan distribuciones uniformes sin correlaciones entre variables. Esto es menos realista que los generadores de los otros proyectos.

---

## 🌟 FASE DE MEJORA: RUMBO A LAS 5 ESTRELLAS

### 🛠️ Mejoras Técnicas Identificadas
1.  ✅ **Documentación Completa:** Creado el `README.md` detallado.
2.  ✅ **Integración de KPIs de Ingeniería:** Agregado el cálculo de MTBF estimado al motor de datos.
3.  ✅ **Refactorización de Arquitectura:** Creación de `data_engine.py` para separar el backend de Streamlit.
4.  ✅ **Versionado y Dependencias:** Creación de `.gitignore` y versiones fijadas en `requirements.txt`.
5.  ✅ **Exportación de Datos:** Añadido botón nativo para descargar la vista actual en CSV.
6.  ✅ **Generador de Datos Realista:** Reescribimos `generar_datos.py` con correlaciones reales (horas de uso = mayor riesgo de falla) simulando Bad Actors.
7.  ✅ **Limpieza de Artefactos:** Exclusión de subcarpetas innecesarias vía `.gitignore`.
8.  ✅ **Tests Unitarios:** Añadida suite `pytest` para validar los cálculos matemáticos del motor de filtrado.

### 💼 Enfoque de Servicio (Futuro)
*   **SAAS Industrial:** Configurar el dashboard para manejar múltiples plantas conectándolo a una base de datos SQL.
*   **Alertas Inteligentes:** Integrar notificaciones en tiempo real si el MTBF cae por debajo de umbrales críticos (conectándolo con `cal_mant`).

**Estado:** ⭐⭐⭐⭐⭐ Proyecto finalizado y publicado — 6/6 tests passing.
