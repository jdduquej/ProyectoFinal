# 🛡️ PredictaVIF — Sistema de Predicción de Violencia Intrafamiliar

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![DataRobot](https://img.shields.io/badge/DataRobot-AutoML-00A2E8?style=for-the-badge&logo=databricks&logoColor=white)
![License](https://img.shields.io/badge/Licencia-MIT-1ABC9C?style=for-the-badge)

**Aplicación de Machine Learning para la predicción y alerta temprana de riesgo de violencia intrafamiliar en Colombia.**

[Ver Demo](#) · [Documentación DataRobot](https://app.datarobot.com/docs) · [Reportar Bug](issues)

</div>

---

## 📌 Descripción del Proyecto

**PredictaVIF** es un sistema de alerta temprana desarrollado como **Proyecto Final de Machine Learning**, que utiliza un modelo de clasificación binaria entrenado en **DataRobot AutoML** para predecir el riesgo de violencia intrafamiliar a partir de variables sociodemográficas y geoespaciales de registros oficiales de Colombia.

La aplicación consume el modelo desplegado en DataRobot mediante su **API REST** en tiempo real, presentando los resultados en una interfaz web profesional construida con **Streamlit**.

---

## 🧠 Arquitectura del Modelo

```
Dataset CSV (registros VIF Colombia)
        │
        ▼
┌─────────────────────┐
│   DataRobot AutoML  │  ← Entrenamiento, validación, selección de algoritmo
│   Clasificación     │
│   Binaria           │
└────────┬────────────┘
         │ Deploy → REST API Endpoint
         ▼
┌─────────────────────┐
│   Streamlit App     │  ← Interfaz de usuario + lógica de negocio
│   (app.py)          │
└─────────────────────┘
```

### Features del Modelo

| Feature | Tipo | Importancia |
|---|---|---|
| `MUNICIPIO` | Categórica | ████████████ 92% |
| `DEPARTAMENTO` | Categórica | █████████░░░ 74% |
| `ARMAS MEDIOS` | Categórica | ████░░░░░░░░ 31% |
| `GRUPO ETARIO` | Categórica | ██░░░░░░░░░░ 18% |
| `GENERO` | Categórica | █░░░░░░░░░░░ 12% |
| `FECHA_DT` | Fecha | █░░░░░░░░░░░ 8% |

### Variable Objetivo

Clasificación binaria sobre el tipo/severidad del evento de violencia intrafamiliar registrado.

---

## 🚀 Instalación y Uso Local

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/predictavif.git
cd predictavif
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar credenciales de DataRobot

Crea el archivo `.streamlit/secrets.toml`:

```toml
DATAROBOT_API_KEY       = "tu_api_key_aqui"
DATAROBOT_DEPLOYMENT_ID = "tu_deployment_id_aqui"
DATAROBOT_HOST          = "https://app.datarobot.com"
DATAROBOT_KEY           = ""   # Si tu deployment requiere DataRobot-Key header
```

> ⚠️ **Importante:** Nunca subas el archivo `secrets.toml` a GitHub. Ya está incluido en `.gitignore`.

### 4. Ejecutar la aplicación

```bash
streamlit run app.py
```

La app estará disponible en `http://localhost:8501`.

---

## ☁️ Despliegue en Streamlit Community Cloud

1. Sube el repositorio a **GitHub** (asegúrate de que `secrets.toml` esté en `.gitignore`)
2. Ve a [share.streamlit.io](https://share.streamlit.io) e inicia sesión con GitHub
3. Crea una nueva app apuntando a `app.py`
4. En **Advanced Settings → Secrets**, pega las variables:

```toml
DATAROBOT_API_KEY       = "tu_api_key"
DATAROBOT_DEPLOYMENT_ID = "tu_deployment_id"
DATAROBOT_HOST          = "https://app.datarobot.com"
```

5. Haz clic en **Deploy** 🚀

---

## 📁 Estructura del Proyecto

```
predictavif/
├── app.py                  # Aplicación principal Streamlit
├── requirements.txt        # Dependencias Python
├── .gitignore              # Archivos excluidos de Git
├── .streamlit/
│   └── secrets.toml        # Credenciales locales (NO subir a GitHub)
└── README.md               # Este archivo
```

---

## 🔗 Endpoint de DataRobot

La app consume el siguiente endpoint:

```
POST https://app.datarobot.com/api/v2/deployments/{DEPLOYMENT_ID}/predictions
```

**Headers:**
```
Authorization: Bearer {API_KEY}
Content-Type:  application/json; charset=UTF-8
```

**Payload de ejemplo:**
```json
{
  "data": [{
    "MUNICIPIO":     "MEDELLÍN",
    "DEPARTAMENTO":  "ANTIOQUIA",
    "ARMAS MEDIOS":  "CONTUNDENTES",
    "GRUPO ETARIO":  "ADULTO (29-59)",
    "GENERO":        "FEMENINO",
    "FECHA_DT":      "2024-03-15"
  }]
}
```

---

## 🎯 Interpretación de Resultados

| Nivel | Probabilidad | Acción Recomendada |
|---|---|---|
| 🟢 **BAJO** | < 40% | Seguimiento estándar |
| 🟡 **MEDIO** | 40% – 69% | Seguimiento activo y medidas preventivas |
| 🔴 **ALTO** | ≥ 70% | Intervención inmediata · Activar protocolos de protección |

> ⚠️ Los resultados son de carácter **orientativo y probabilístico**. No sustituyen el criterio de profesionales en trabajo social, psicología o seguridad.

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología |
|---|---|
| Frontend / UI | Streamlit 1.32+ |
| ML Platform | DataRobot AutoML |
| API Consumo | REST · `requests` |
| Lenguaje | Python 3.10+ |
| Despliegue | Streamlit Community Cloud |

---

## 👥 Autores

Desarrollado como Proyecto Final del curso de **Machine Learning**.

---

## 📄 Licencia

Distribuido bajo la Licencia MIT. Ver `LICENSE` para más información.

---

<div align="center">
<sub>🛡️ PredictaVIF · Machine Learning para el bien social · Colombia</sub>
</div>
