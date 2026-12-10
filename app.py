import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# --- 1. CONFIGURACIÓN Y DISEÑO FORMAL ---
st.set_page_config(page_title="Simulador EDO - Modelo Logístico", layout="wide")

# CSS con colores dinámicos para modo claro/oscuro
st.markdown("""
    <style>
    .main-title { 
        font-size: 36px !important; 
        font-weight: 700; 
        text-align: center; 
        color: var(--text-color); 
        font-family: 'Georgia', serif;
        margin-bottom: 5px;
    }
    .sub-title { 
        font-size: 18px; 
        color: var(--text-color); 
        text-align: center; 
        opacity: 0.7;
        margin-bottom: 30px; 
        font-family: 'Georgia', serif;
    }
    .metric-box { 
        background-color: var(--secondary-background-color); 
        padding: 20px; 
        border-radius: 10px; 
        border-top: 4px solid #1f77b4; 
        text-align: center;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    .metric-title { 
        font-size: 13px; 
        color: var(--text-color); 
        opacity: 0.7;
        font-weight: 600; 
        text-transform: uppercase; 
        letter-spacing: 1px; 
    }
    .metric-value { 
        font-size: 26px; 
        font-weight: bold; 
        color: #1f77b4; 
        font-family: 'Georgia', serif;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Modelo Logístico de Congestión en Redes</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Análisis Matemático y Simulación Computacional de Ecuaciones Diferenciales</div>', unsafe_allow_html=True)

# --- 2. BARRA LATERAL CON CASOS DE ESTUDIO ---
st.sidebar.header("Parámetros de la Red")

caso = st.sidebar.selectbox(
    "Seleccionar Escenario de Estudio:",
    ["Personalizado", "Caso 1: Red Normal (Crecimiento Moderado)", "Caso 2: Ataque DDoS (Saturación Rápida)", "Caso 3: Ampliación 5G (Alta Capacidad)"]
)

# Asignación de valores según el caso
if caso == "Caso 1: Red Normal (Crecimiento Moderado)":
    val_L, val_k, val_y0 = 1000, 0.5, 10
elif caso == "Caso 2: Ataque DDoS (Saturación Rápida)":
    val_L, val_k, val_y0 = 300, 1.8, 5
elif caso == "Caso 3: Ampliación 5G (Alta Capacidad)":
    val_L, val_k, val_y0 = 2500, 0.3, 20
else:
    val_L, val_k, val_y0 = 1000, 0.5, 10

L = st.sidebar.slider("Capacidad Máxima (L) [Mbps]", 100, 3000, val_L, 50)
k = st.sidebar.slider("Tasa de Crecimiento (k)", 0.1, 2.0, val_k, 0.1)
y0 = st.sidebar.slider("Tráfico Inicial (y0) [Mbps]", 1, 200, val_y0, 1)

# --- 3. CÁLCULOS MATEMÁTICOS ---
t = np.linspace(0, 40, 400)
A = (L - y0) / y0
y = L / (1 + A * np.exp(-k * t))
dydt = k * y * (1 - y/L)
t_inflexion = -np.log(1/A) / k if A > 0 else 0

# --- 4. PESTAÑAS ---
tab1, tab2, tab3 = st.tabs(["Simulación Gráfica", "Desarrollo Matemático", "Datos y Análisis"])

# ==========================================
# PESTAÑA 1: SIMULACIÓN GRÁFICA
# ==========================================
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    col1.markdown(f'<div class="metric-box"><div class="metric-title">Capacidad (L)</div><div class="metric-value">{L} Mbps</div></div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="metric-box"><div class="metric-title">Punto Inflexión (L/2)</div><div class="metric-value">{L/2} Mbps</div></div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="metric-box"><div class="metric-title">Tiempo a Inflexión</div><div class="metric-value">{max(0, t_inflexion):.2f} h</div></div>', unsafe_allow_html=True)
    col4.markdown(f'<div class="metric-box"><div class="metric-title">Tráfico Inicial (y0)</div><div class="metric-value">{y0} Mbps</div></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    c1, c2 = st.columns(2)
    with c1:
        fig1, ax1 = plt.subplots(figsize=(6, 5))
        ax1.plot(t, y, color='#1f77b4', linewidth=3, label='Tráfico \(y(t)\)')
        ax1.axhline(y=L, color='red', linestyle='--', linewidth=2, label=f'Límite (L={L})')
        ax1.axvline(x=t_inflexion, color='orange', linestyle=':', linewidth=2, label='Punto de Inflexión')
        ax1.set_title("Curva Logística \(y(t)\) vs Tiempo", fontname='Georgia')
        ax1.set_xlabel("Tiempo (Horas)", fontname='Georgia')
        ax1.set_ylabel("Tráfico (Mbps)", fontname='Georgia')
        ax1.grid(True, linestyle=':', alpha=0.6)
        ax1.fill_between(t, y, color='#1f77b4', alpha=0.1)
        ax1.legend()
        st.pyplot(fig1)
    
    with c2:
        fig2, ax2 = plt.subplots(figsize=(6, 5))
        ax2.plot(t, dydt, color='#2ca02c', linewidth=3, label='Tasa de Cambio \(dy/dt\)')
        ax2.axvline(x=t_inflexion, color='orange', linestyle=':', linewidth=2)
        ax2.set_title("Velocidad de Crecimiento \(dy/dt\) vs Tiempo", fontname='Georgia')
        ax2.set_xlabel("Tiempo (Horas)", fontname='Georgia')
        ax2.set_ylabel("dy/dt (Mbps/h)", fontname='Georgia')
        ax2.grid(True, linestyle=':', alpha=0.6)
        ax2.fill_between(t, dydt, color='#2ca02c', alpha=0.1)
        ax2.legend()
        st.pyplot(fig2)

    st.markdown("---")
    st.markdown("### Diagrama de Fase: Campo de Pendientes")
    fig3, ax3 = plt.subplots(figsize=(12, 4))
    y_range = np.linspace(0, L, 100)
    dydt_range = k * y_range * (1 - y_range/L)
    ax3.plot(y_range, dydt_range, color='#9467bd', linewidth=4, label='\(dy/dt\) vs \(y\)')
    ax3.axhline(y=0, color='black', linestyle='-', linewidth=1)
    ax3.axvline(x=L, color='red', linestyle='--', label='Límite (L)')
    ax3.axvline(x=L/2, color='orange', linestyle='--', label='Punto de Inflexión (L/2)')
    ax3.scatter(L/2, max(dydt_range), color='red', zorder=5, s=100)
    ax3.annotate('Máxima Tasa de Crecimiento', xy=(L/2, max(dydt_range)), xytext=(L/2 + 100, max(dydt_range)),
                 arrowprops=dict(facecolor='black', shrink=0.05), fontname='Georgia')
    ax3.set_xlabel("Tráfico (y) [Mbps]", fontname='Georgia')
    ax3.set_ylabel("Tasa de Cambio (dy/dt)", fontname='Georgia')
    ax3.grid(True, linestyle=':', alpha=0.6)
    ax3.legend()
    st.pyplot(fig3)

# ==========================================
# PESTAÑA 2: DESARROLLO MATEMÁTICO
# ==========================================
with tab2:
    st.markdown("### 1. Planteamiento de la Ecuación Diferencial")
    st.markdown("El modelo logístico se define como una EDO de primer orden no lineal:")
    st.latex(r"\frac{dy}{dt} = k \cdot y \left(1 - \frac{y}{L}\right)")
    
    st.markdown("### 2. Separación de Variables")
    st.markdown("Para resolverla, separamos las variables \(y\) y \(t\):")
    st.latex(r"\frac{dy}{y \left(1 - \frac{y}{L}\right)} = k \, dt")
    
    st.markdown("### 3. Integración por Fracciones Parciales")
    st.markdown("Descomponemos la fracción del lado izquierdo:")
    st.latex(r"\int \left( \frac{1}{y} + \frac{1/L}{1 - \frac{y}{L}} \right) dy = \int k \, dt")
    st.markdown("Integrando obtenemos:")
    st.latex(r"\ln|y| - \ln\left|1 - \frac{y}{L}\right| = kt + C")
    st.latex(r"\ln \left| \frac{y}{1 - \frac{y}{L}} \right| = kt + C")
    
    st.markdown("### 4. Solución General")
    st.markdown("Aplicando la exponencial y despejando \(y(t)\), llegamos a la solución general:")
    st.latex(r"y(t) = \frac{L}{1 + A e^{-kt}}")
    st.markdown("Donde la constante \(A\) se determina con la condición inicial \(y(0) = y_0\):")
    st.latex(r"A = \frac{L - y_0}{y_0}")

    st.markdown("### 5. Solución Particular (Con los datos seleccionados)")
    st.info(f"Sustituyendo los valores actuales (\(L={L}\), \(k={k}\), \(y_0={y0}\)):")
    st.latex(rf"A = \frac{{{L} - {y0}}}{{{y0}}} = {A:.4f}")
    st.latex(rf"y(t) = \frac{{{L}}}{{1 + {A:.4f} e^{{-{k}t}}}}")

    st.markdown("### 6. Análisis Asintótico (Límite al Infinito)")
    st.markdown("Evaluamos el comportamiento cuando el tiempo tiende a infinito:")
    st.latex(r"\lim_{t \to \infty} y(t) = \lim_{t \to \infty} \frac{L}{1 + A e^{-kt}} = \frac{L}{1 + 0} = L")
    st.success(f"Conclusión Matemática: La función es asintóticamente estable y el tráfico nunca superará el límite físico de L = {L} Mbps.")

# ==========================================
# PESTAÑA 3: DATOS Y ANÁLISIS
# ==========================================
with tab3:
    st.markdown("### Simulador de Punto en el Tiempo")
    st.markdown("Seleccione una hora específica para evaluar la función y su derivada en ese instante.")
    
    t_sim = st.slider("Seleccione el tiempo (Horas):", 0.0, 40.0, 10.0, 0.5)
    
    y_sim = L / (1 + A * np.exp(-k * t_sim))
    dydt_sim = k * y_sim * (1 - y_sim/L)
    
    col_a, col_b = st.columns(2)
    col_a.info(f"Tráfico en t = {t_sim} h: **{y_sim:.2f} Mbps**")
    col_b.warning(f"Tasa de Crecimiento (dy/dt): **{dydt_sim:.2f} Mbps/h**")
    
    st.markdown("---")
    st.markdown("### Tabla de Datos Generada")
    st.markdown("Los datos presentados a continuación pueden ser exportados para su análisis en el informe.")
    
    df = pd.DataFrame({
        'Tiempo (Horas)': np.round(t[::40], 1),
        'Tráfico y(t) (Mbps)': np.round(y[::40], 2),
        'Tasa de Cambio dy/dt': np.round(dydt[::40], 2)
    })
    st.dataframe(df, use_container_width=True, height=400)