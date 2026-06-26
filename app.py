"""
Sistema de Predicción de Violencia Intrafamiliar
Proyecto Final - Machine Learning con DataRobot
"""

import streamlit as st
import requests
import json
import pandas as pd
from datetime import datetime
import time

# ─────────────────────────────────────────────
# CONFIGURACIÓN DE PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="PredictaVIF · Sistema de Alerta Temprana",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CSS PERSONALIZADO
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Variables globales ── */
:root {
    --navy:     #0D1B2A;
    --navy-mid: #1A2E45;
    --navy-lt:  #243B55;
    --teal:     #1ABC9C;
    --teal-dk:  #148F77;
    --red:      #E74C3C;
    --amber:    #F39C12;
    --white:    #F0F4F8;
    --muted:    #8CA0B3;
    --card-bg:  #162032;
}

/* ── Reset global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0D1B2A 0%, #1A2E45 60%, #0D1B2A 100%);
    min-height: 100vh;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1520 0%, #162032 100%) !important;
    border-right: 1px solid rgba(26,188,156,0.15);
}
[data-testid="stSidebar"] * {
    color: var(--white) !important;
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stDateInput label,
[data-testid="stSidebar"] .stTextInput label {
    color: var(--muted) !important;
    font-size: 0.75rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Selectbox: contenedor visible ── */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(26,188,156,0.25) !important;
    border-radius: 8px !important;
}
/* Texto seleccionado dentro del select */
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #F0F4F8 !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
}
/* Placeholder / valor por defecto */
[data-testid="stSidebar"] [data-baseweb="select"] [data-testid="stMarkdownContainer"] p {
    color: #F0F4F8 !important;
}
/* Dropdown abierto — fondo de opciones */
[data-baseweb="popover"] ul {
    background: #1A2E45 !important;
}
[data-baseweb="popover"] li {
    color: #F0F4F8 !important;
    font-size: 0.85rem !important;
}
[data-baseweb="popover"] li:hover {
    background: rgba(26,188,156,0.15) !important;
}

/* ── Date input ── */
[data-testid="stSidebar"] [data-testid="stDateInput"] input,
[data-testid="stSidebar"] input[type="text"],
[data-testid="stSidebar"] input {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(26,188,156,0.25) !important;
    color: #F0F4F8 !important;
    border-radius: 8px !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
}
/* Ícono de calendario */
[data-testid="stSidebar"] [data-testid="stDateInput"] button svg {
    fill: #1ABC9C !important;
    stroke: #1ABC9C !important;
}

/* ── Cards ── */
.kpi-card {
    background: linear-gradient(135deg, #162032 0%, #1a2e45 100%);
    border: 1px solid rgba(26,188,156,0.12);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    box-shadow: 0 4px 24px rgba(0,0,0,0.3);
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: rgba(26,188,156,0.35);
}
.kpi-value {
    font-size: 2.2rem;
    font-weight: 800;
    color: var(--teal);
    line-height: 1;
    margin: 0.4rem 0;
}
.kpi-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

/* ── Header principal ── */
.main-header {
    background: linear-gradient(135deg, #0a1520 0%, #162032 100%);
    border: 1px solid rgba(26,188,156,0.15);
    border-radius: 20px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.main-header::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--teal), #3498DB, var(--teal));
    animation: shimmer 3s ease-in-out infinite;
}
@keyframes shimmer {
    0%,100% { opacity: 1; }
    50%      { opacity: 0.6; }
}
.header-title {
    font-size: 2rem;
    font-weight: 800;
    color: var(--white);
    margin: 0;
    letter-spacing: -0.02em;
}
.header-subtitle {
    font-size: 0.9rem;
    color: var(--muted);
    margin: 0.4rem 0 0 0;
    font-weight: 400;
}
.header-badge {
    display: inline-block;
    background: rgba(26,188,156,0.15);
    color: var(--teal);
    border: 1px solid rgba(26,188,156,0.3);
    border-radius: 20px;
    padding: 0.25rem 0.9rem;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}

/* ── Gauge / resultado ── */
.result-card {
    background: linear-gradient(135deg, #0f1e2e 0%, #162032 100%);
    border-radius: 20px;
    padding: 2rem;
    border: 1px solid rgba(26,188,156,0.15);
    box-shadow: 0 8px 40px rgba(0,0,0,0.4);
}
.result-title {
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 0.5rem;
}

/* ── Risk bar ── */
.risk-bar-outer {
    background: rgba(255,255,255,0.06);
    border-radius: 100px;
    height: 14px;
    margin: 1rem 0 0.4rem 0;
    overflow: hidden;
}
.risk-bar-inner {
    height: 100%;
    border-radius: 100px;
    transition: width 0.8s cubic-bezier(0.4,0,0.2,1);
}

/* ── Alert badge ── */
.alert-high {
    background: rgba(231,76,60,0.15);
    border: 1px solid rgba(231,76,60,0.4);
    color: #FF6B6B;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}
.alert-medium {
    background: rgba(243,156,18,0.12);
    border: 1px solid rgba(243,156,18,0.35);
    color: #F8C471;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}
.alert-low {
    background: rgba(26,188,156,0.1);
    border: 1px solid rgba(26,188,156,0.3);
    color: #1ABC9C;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}
.alert-title {
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 0.3rem;
}
.alert-body {
    font-size: 0.82rem;
    opacity: 0.85;
    line-height: 1.5;
}

/* ── Feature chips ── */
.feature-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.6rem;
    margin-top: 1rem;
}
.feature-chip {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 0.65rem 0.9rem;
}
.chip-label {
    font-size: 0.65rem;
    color: var(--muted);
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.chip-value {
    font-size: 0.85rem;
    color: var(--white);
    font-weight: 600;
    margin-top: 0.1rem;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* ── Botón principal ── */
.stButton > button {
    background: linear-gradient(135deg, #1ABC9C 0%, #148F77 100%) !important;
    color: #0D1B2A !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 2rem !important;
    width: 100% !important;
    letter-spacing: 0.03em;
    box-shadow: 0 4px 20px rgba(26,188,156,0.3) !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 28px rgba(26,188,156,0.45) !important;
}

/* ── Divider ── */
.h-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(26,188,156,0.2), transparent);
    margin: 1.5rem 0;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(26,188,156,0.2); border-radius: 3px; }

/* ── Ocultar elementos de Streamlit ── */
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CONSTANTES
# ─────────────────────────────────────────────
MUNICIPIOS = sorted([
    "BOGOTÁ D.C.", "MEDELLÍN", "CALI", "BARRANQUILLA", "BUCARAMANGA",
    "CARTAGENA", "CÚCUTA", "PEREIRA", "MANIZALES", "IBAGUÉ",
    "SANTA MARTA", "VILLAVICENCIO", "PASTO", "MONTERÍA", "NEIVA",
    "ARMENÍA", "VALLEDUPAR", "POPAYÁN", "SINCELEJO", "TUNJA",
    "FLORENCIA", "RIOHACHA", "QUIBDÓ", "MOCOA", "YOPAL",
    "SAN JOSÉ DEL GUAVIARE", "MITÚ", "INÍRIDA", "LETICIA", "PUERTO CARREÑO",
])

DEPARTAMENTOS = sorted([
    "ANTIOQUIA", "CUNDINAMARCA", "VALLE DEL CAUCA", "ATLÁNTICO",
    "SANTANDER", "BOLÍVAR", "NORTE DE SANTANDER", "RISARALDA",
    "CALDAS", "TOLIMA", "MAGDALENA", "META", "NARIÑO", "CÓRDOBA",
    "HUILA", "QUINDÍO", "CESAR", "CAUCA", "SUCRE", "BOYACÁ",
    "CAQUETÁ", "LA GUAJIRA", "CHOCÓ", "PUTUMAYO", "CASANARE",
    "GUAVIARE", "VAUPÉS", "GUAINÍA", "AMAZONAS", "VICHADA",
])

ARMAS_MEDIOS = sorted([
    "CONTUNDENTES", "CORTANTE", "CORTOPUNZANTE", "SIN EMPLEO DE ARMAS",
    "ARMA DE FUEGO", "ESCOPOLAMINA/BURUNDANGA", "QUIMICOS",
    "ARMA ELECTRICA", "ASFIXIA", "SIN DETERMINAR",
])

GRUPOS_ETARIOS = [
    "PRIMERA INFANCIA (0-5)", "INFANCIA (6-11)", "ADOLESCENTE (12-17)",
    "JOVEN (18-28)", "ADULTO (29-59)", "ADULTO MAYOR (60+)",
]

GENEROS = ["MASCULINO", "FEMENINO", "INTERSEXUAL", "NO REPORTADO"]


# ─────────────────────────────────────────────
# FUNCIÓN DE PREDICCIÓN DATAROBOT
# ─────────────────────────────────────────────
def hacer_prediccion(municipio, departamento, armas_medios, grupo_etario, genero, fecha_dt):
    """Llama al endpoint REST de DataRobot y retorna el resultado."""
    api_key        = st.secrets.get("DATAROBOT_API_KEY", "")
    deployment_id  = st.secrets.get("DATAROBOT_DEPLOYMENT_ID", "")
    host           = st.secrets.get("DATAROBOT_HOST", "https://app.datarobot.com")

    if not api_key or not deployment_id:
        st.error("⚠️  Configura DATAROBOT_API_KEY y DATAROBOT_DEPLOYMENT_ID en los Secrets de Streamlit.")
        return None

    url = f"{host}/api/v2/deployments/{deployment_id}/predictions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type":  "application/json; charset=UTF-8",
        "DataRobot-Key": st.secrets.get("DATAROBOT_KEY", ""),
    }

    # DataRobot espera un array directo de objetos como body
    payload = [{
        "MUNICIPIO":      municipio,
        "DEPARTAMENTO":   departamento,
        "ARMAS MEDIOS":   armas_medios,
        "GRUPO ETARIO":   grupo_etario,
        "GENERO":         genero,
        "FECHA_DT":       fecha_dt,
    }]

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.HTTPError as e:
        st.error(f"Error HTTP {resp.status_code}: {resp.text}")
        return None
    except requests.exceptions.ConnectionError:
        st.error("No se pudo conectar con DataRobot. Verifica tu conexión y el HOST.")
        return None
    except Exception as e:
        st.error(f"Error inesperado: {str(e)}")
        return None


def extraer_probabilidad(resultado):
    """Extrae la probabilidad de la clase positiva de la respuesta de DataRobot.
    
    La respuesta tiene forma:
    {
      "data": [
        {
          "rowId": 0,
          "prediction": 1,
          "predictionValues": [
            {"label": 0, "value": 0.23},
            {"label": 1, "value": 0.77}
          ]
        }
      ]
    }
    """
    try:
        pred = resultado["data"][0]
        prediccion = pred.get("prediction", "N/A")

        # Buscar probabilidad de la clase positiva en predictionValues
        pred_values = pred.get("predictionValues", [])
        if pred_values:
            # Clase positiva: label == 1 o label == "1" o label == True
            for pv in pred_values:
                lbl = pv.get("label")
                if lbl in (1, "1", True, 1.0):
                    return float(pv["value"]), prediccion
            # Si no encontramos la clase 1, devolver el máximo
            max_pv = max(pred_values, key=lambda x: x["value"])
            return float(max_pv["value"]), prediccion

        # Fallback: respuesta estilo columnar (compatibilidad)
        for key in ["class_1.0_PREDICTION", "class_1_PREDICTION", "class_True_PREDICTION"]:
            if key in pred:
                return float(pred[key]), prediccion

        return float(pred.get("prediction", 0)), prediccion
    except Exception:
        return None, None


def nivel_riesgo(prob):
    """Retorna nivel, color y descripción según probabilidad."""
    if prob >= 0.70:
        return "ALTO", "#E74C3C", "alert-high", "🔴"
    elif prob >= 0.40:
        return "MEDIO", "#F39C12", "alert-medium", "🟡"
    else:
        return "BAJO", "#1ABC9C", "alert-low", "🟢"


def color_barra(prob):
    if prob >= 0.70:
        return "linear-gradient(90deg, #E74C3C, #C0392B)"
    elif prob >= 0.40:
        return "linear-gradient(90deg, #F39C12, #E67E22)"
    else:
        return "linear-gradient(90deg, #1ABC9C, #148F77)"


# ─────────────────────────────────────────────
# SIDEBAR — FORMULARIO DE ENTRADA
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 1.5rem 0;">
        <div style="font-size:2.5rem; margin-bottom:0.4rem;">🛡️</div>
        <div style="font-size:1rem; font-weight:700; color:#F0F4F8; letter-spacing:-0.01em;">PredictaVIF</div>
        <div style="font-size:0.7rem; color:#8CA0B3; margin-top:0.2rem;">Sistema de Alerta Temprana</div>
        <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(26,188,156,0.3),transparent); margin:1rem 0;"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p style="color:#8CA0B3; font-size:0.7rem; font-weight:600; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.8rem;">📋 Datos del Caso</p>', unsafe_allow_html=True)

    municipio = st.selectbox("Municipio", MUNICIPIOS, index=0)
    departamento = st.selectbox("Departamento", DEPARTAMENTOS, index=0)

    st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#8CA0B3; font-size:0.7rem; font-weight:600; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.8rem;">👤 Perfil de la Víctima</p>', unsafe_allow_html=True)

    grupo_etario = st.selectbox("Grupo Etario", GRUPOS_ETARIOS, index=3)
    genero = st.selectbox("Género", GENEROS, index=1)

    st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#8CA0B3; font-size:0.7rem; font-weight:600; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.8rem;">⚠️ Circunstancias</p>', unsafe_allow_html=True)

    armas_medios = st.selectbox("Armas / Medios", ARMAS_MEDIOS, index=0)
    fecha_dt = st.date_input("Fecha del Hecho", value=datetime.today())

    st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)
    analizar = st.button("🔍  Analizar Caso", use_container_width=True)

    st.markdown("""
    <div style="margin-top:2rem; padding:0.8rem; background:rgba(26,188,156,0.05); border-radius:10px; border:1px solid rgba(26,188,156,0.1);">
        <p style="font-size:0.65rem; color:#8CA0B3; margin:0; line-height:1.6;">
        ℹ️ Este sistema usa un modelo de ML entrenado con datos oficiales de Colombia. 
        Los resultados son probabilísticos y deben complementar, no reemplazar, el criterio profesional.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CONTENIDO PRINCIPAL
# ─────────────────────────────────────────────

# ── Header ──
st.markdown("""
<div class="main-header">
    <div class="header-badge">🤖 Powered by DataRobot · Machine Learning</div>
    <h1 class="header-title">Sistema de Predicción de<br>Violencia Intrafamiliar</h1>
    <p class="header-subtitle">
        Modelo de clasificación binaria entrenado con registros oficiales de Colombia · 
        Proyecto Final de Machine Learning
    </p>
</div>
""", unsafe_allow_html=True)

# ── KPIs ──
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Variables del Modelo</div>
        <div class="kpi-value">6</div>
        <div class="kpi-label">Features Activas</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Plataforma</div>
        <div class="kpi-value" style="font-size:1.4rem;">DR</div>
        <div class="kpi-label">DataRobot AutoML</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Tipo de Modelo</div>
        <div class="kpi-value" style="font-size:1.3rem;">BIN</div>
        <div class="kpi-label">Clasificación Binaria</div>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">API</div>
        <div class="kpi-value" style="font-size:1.2rem;">REST</div>
        <div class="kpi-label">Predicción en Tiempo Real</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div style="height:1.5rem;"></div>', unsafe_allow_html=True)

# ── Columnas: Resultado + Features ──
col_res, col_feat = st.columns([3, 2], gap="large")

with col_res:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.markdown('<p class="result-title">📊 Resultado del Análisis</p>', unsafe_allow_html=True)

    if not analizar:
        # Estado inicial
        st.markdown("""
        <div style="text-align:center; padding:3rem 1rem;">
            <div style="font-size:3.5rem; margin-bottom:1rem; opacity:0.4;">🛡️</div>
            <p style="color:#8CA0B3; font-size:0.9rem; line-height:1.6;">
                Completa los datos del caso en el panel izquierdo<br>
                y presiona <strong style="color:#1ABC9C;">Analizar Caso</strong> para obtener la predicción.
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Llamar al modelo
        with st.spinner("Consultando modelo en DataRobot..."):
            time.sleep(0.5)  # UX visual
            resultado = hacer_prediccion(
                municipio=municipio,
                departamento=departamento,
                armas_medios=armas_medios,
                grupo_etario=grupo_etario,
                genero=genero,
                fecha_dt=str(fecha_dt),
            )

        if resultado:
            prob, prediccion = extraer_probabilidad(resultado)

            if prob is not None:
                nivel, color, css_class, emoji = nivel_riesgo(prob)
                pct = int(prob * 100)
                grad = color_barra(prob)

                # Probabilidad grande
                st.markdown(f"""
                <div style="text-align:center; margin:0.5rem 0 1rem 0;">
                    <div style="font-size:4.5rem; font-weight:800; color:{color}; line-height:1; letter-spacing:-0.03em;">
                        {pct}<span style="font-size:2rem;">%</span>
                    </div>
                    <div style="font-size:0.75rem; color:#8CA0B3; font-weight:600; text-transform:uppercase; letter-spacing:0.1em; margin-top:0.3rem;">
                        Probabilidad de Riesgo
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Barra de riesgo
                st.markdown(f"""
                <div class="risk-bar-outer">
                    <div class="risk-bar-inner" style="width:{pct}%; background:{grad};"></div>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:0.65rem; color:#8CA0B3; font-weight:600;">
                    <span>BAJO</span><span>MEDIO</span><span>ALTO</span>
                </div>
                """, unsafe_allow_html=True)

                # Badge de nivel
                if nivel == "ALTO":
                    st.markdown(f"""
                    <div class="alert-high">
                        <div class="alert-title">{emoji} Riesgo {nivel} Detectado</div>
                        <div class="alert-body">
                            El perfil analizado presenta características consistentes con situaciones de alto riesgo de violencia intrafamiliar. 
                            Se recomienda <strong>intervención inmediata</strong> y activación de protocolos de protección.
                        </div>
                    </div>""", unsafe_allow_html=True)
                elif nivel == "MEDIO":
                    st.markdown(f"""
                    <div class="alert-medium">
                        <div class="alert-title">{emoji} Riesgo {nivel} Identificado</div>
                        <div class="alert-body">
                            El caso presenta factores de riesgo moderados. Se recomienda 
                            <strong>seguimiento activo</strong> y medidas preventivas de protección.
                        </div>
                    </div>""", unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="alert-low">
                        <div class="alert-title">{emoji} Riesgo {nivel}</div>
                        <div class="alert-body">
                            El perfil analizado no presenta características de alto riesgo según el modelo. 
                            Se recomienda continuar con el <strong>seguimiento estándar</strong> del caso.
                        </div>
                    </div>""", unsafe_allow_html=True)

                # Metadata
                st.markdown(f"""
                <div style="display:flex; gap:1rem; margin-top:1rem;">
                    <div style="flex:1; background:rgba(255,255,255,0.04); border-radius:10px; padding:0.7rem; text-align:center;">
                        <div style="font-size:0.65rem; color:#8CA0B3; font-weight:600; text-transform:uppercase; letter-spacing:0.08em;">Predicción</div>
                        <div style="font-size:0.9rem; font-weight:700; color:#F0F4F8; margin-top:0.2rem;">{prediccion}</div>
                    </div>
                    <div style="flex:1; background:rgba(255,255,255,0.04); border-radius:10px; padding:0.7rem; text-align:center;">
                        <div style="font-size:0.65rem; color:#8CA0B3; font-weight:600; text-transform:uppercase; letter-spacing:0.08em;">Nivel de Riesgo</div>
                        <div style="font-size:0.9rem; font-weight:700; color:{color}; margin-top:0.2rem;">{nivel}</div>
                    </div>
                    <div style="flex:1; background:rgba(255,255,255,0.04); border-radius:10px; padding:0.7rem; text-align:center;">
                        <div style="font-size:0.65rem; color:#8CA0B3; font-weight:600; text-transform:uppercase; letter-spacing:0.08em;">Fecha Análisis</div>
                        <div style="font-size:0.9rem; font-weight:700; color:#F0F4F8; margin-top:0.2rem;">{datetime.now().strftime('%d/%m/%Y')}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            else:
                st.warning("No se pudo extraer la probabilidad de la respuesta del modelo.")
                st.json(resultado)

    st.markdown('</div>', unsafe_allow_html=True)

with col_feat:
    # Features del caso
    st.markdown(f"""
    <div class="result-card">
        <p class="result-title">📋 Variables Analizadas</p>
        <div class="feature-grid">
            <div class="feature-chip">
                <div class="chip-label">Municipio</div>
                <div class="chip-value">{municipio}</div>
            </div>
            <div class="feature-chip">
                <div class="chip-label">Departamento</div>
                <div class="chip-value">{departamento}</div>
            </div>
            <div class="feature-chip">
                <div class="chip-label">Armas / Medios</div>
                <div class="chip-value">{armas_medios}</div>
            </div>
            <div class="feature-chip">
                <div class="chip-label">Grupo Etario</div>
                <div class="chip-value">{grupo_etario}</div>
            </div>
            <div class="feature-chip">
                <div class="chip-label">Género</div>
                <div class="chip-value">{genero}</div>
            </div>
            <div class="feature-chip">
                <div class="chip-label">Fecha del Hecho</div>
                <div class="chip-value">{str(fecha_dt)}</div>
            </div>
        </div>
        <div class="h-divider"></div>
        <p class="result-title">🏆 Importancia de Features</p>
        <div style="margin-top:0.8rem;">
    """, unsafe_allow_html=True)

    # Barras de importancia (basadas en imagen del modelo)
    features_importance = [
        ("MUNICIPIO",      92),
        ("DEPARTAMENTO",   74),
        ("ARMAS MEDIOS",   31),
        ("GRUPO ETARIO",   18),
        ("GENERO",         12),
        ("FECHA_DT",        8),
    ]
    for feat, imp in features_importance:
        pct_f = imp
        st.markdown(f"""
        <div style="margin-bottom:0.7rem;">
            <div style="display:flex; justify-content:space-between; margin-bottom:0.2rem;">
                <span style="font-size:0.72rem; color:#F0F4F8; font-weight:500;">{feat}</span>
                <span style="font-size:0.7rem; color:#8CA0B3; font-weight:600;">{pct_f}%</span>
            </div>
            <div style="background:rgba(255,255,255,0.06); border-radius:100px; height:6px;">
                <div style="width:{pct_f}%; height:100%; background:linear-gradient(90deg,#1ABC9C,#3498DB); border-radius:100px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SECCIÓN INFORMATIVA
# ─────────────────────────────────────────────
st.markdown('<div style="height:2rem;"></div>', unsafe_allow_html=True)
st.markdown('<div class="h-divider"></div>', unsafe_allow_html=True)

info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.markdown("""
    <div class="kpi-card" style="text-align:left; padding:1.5rem;">
        <div style="font-size:1.8rem; margin-bottom:0.6rem;">🤖</div>
        <div style="font-size:0.85rem; font-weight:700; color:#F0F4F8; margin-bottom:0.4rem;">Modelo AutoML</div>
        <div style="font-size:0.75rem; color:#8CA0B3; line-height:1.6;">
            Entrenado en DataRobot usando clasificación binaria. El modelo seleccionó automáticamente 
            el mejor algoritmo según métricas de AUC, Logloss y precisión.
        </div>
    </div>""", unsafe_allow_html=True)

with info_col2:
    st.markdown("""
    <div class="kpi-card" style="text-align:left; padding:1.5rem;">
        <div style="font-size:1.8rem; margin-bottom:0.6rem;">📊</div>
        <div style="font-size:0.85rem; font-weight:700; color:#F0F4F8; margin-bottom:0.4rem;">Datos de Entrenamiento</div>
        <div style="font-size:0.75rem; color:#8CA0B3; line-height:1.6;">
            Dataset de registros oficiales de violencia intrafamiliar en Colombia, 
            con 6 variables predictoras de alta relevancia geoespacial y demográfica.
        </div>
    </div>""", unsafe_allow_html=True)

with info_col3:
    st.markdown("""
    <div class="kpi-card" style="text-align:left; padding:1.5rem;">
        <div style="font-size:1.8rem; margin-bottom:0.6rem;">🔗</div>
        <div style="font-size:0.85rem; font-weight:700; color:#F0F4F8; margin-bottom:0.4rem;">Arquitectura REST</div>
        <div style="font-size:0.75rem; color:#8CA0B3; line-height:1.6;">
            Predicciones en tiempo real mediante el endpoint 
            <code style="background:rgba(26,188,156,0.1); color:#1ABC9C; padding:0.1rem 0.3rem; border-radius:4px;">
            /api/v2/deployments/{id}/predictions</code> de DataRobot.
        </div>
    </div>""", unsafe_allow_html=True)

# ── Footer ──
st.markdown("""
<div style="text-align:center; padding:2.5rem 0 1rem 0;">
    <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(26,188,156,0.2),transparent); margin-bottom:1.5rem;"></div>
    <p style="color:#8CA0B3; font-size:0.72rem; line-height:1.8; margin:0;">
        🛡️ <strong style="color:#F0F4F8;">PredictaVIF</strong> · Sistema de Alerta Temprana para Violencia Intrafamiliar<br>
        Proyecto Final de Machine Learning · DataRobot + Streamlit<br>
        <span style="opacity:0.6;">Los resultados son de carácter orientativo. No sustituyen el criterio de profesionales en trabajo social o seguridad.</span>
    </p>
</div>
""", unsafe_allow_html=True)
