<div align="center">

# 🤖 t3_ml — Proyectos de Machine Learning

**Regresión lineal · Random Forest · Chatbot de Telegram**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?logo=telegram&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Railway](https://img.shields.io/badge/Railway-0B0D0E?logo=railway&logoColor=white)

</div>

Repositorio con varios proyectos de Machine Learning desarrollados durante el programa **Tecnología en Análisis y Desarrollo de Software**: una API de regresión lineal con su frontend, un modelo de Random Forest con interfaz en Streamlit y un chatbot de Telegram. 🚀

---

## 👩‍💻 Autora

| | |
|---|---|
| 👤 **Nombre** | Luna Aguas Mejía |
| 🎫 **Ficha** | 3494620 |
| 🎓 **Programa** | Tecnología en Análisis y Desarrollo de Software |

---

## 🌐 Despliegues

| Proyecto | Enlace |
|---|---|
| ⚙️ Backend del tasador (FastAPI) | [t3ml-production-eb3f089d.up.railway.app](https://t3ml-production-eb3f089d.up.railway.app/) |
| 🖥️ Frontend del tasador (Django) | [radiant-curiosity-production-f8392abf.up.railway.app](https://radiant-curiosity-production-f8392abf.up.railway.app/) |
| 📚 Documentación de la API (Swagger) | [/docs](https://t3ml-production-eb3f089d.up.railway.app/docs) |
| 👁️ Detector de rostros (Computer Vision) | [t3-ml-kappa.vercel.app](https://t3-ml-kappa.vercel.app/) |
| 🩺 Diagnóstico Clínico IA (Random Forest, Streamlit) | [t3mlfastapi.streamlit.app](https://t3mlfastapi.streamlit.app/) |

---

## 📑 Contenido

1. [🗂️ Estructura del repositorio](#️-estructura-del-repositorio)
2. [🏠 Tasador de Viviendas (Regresión lineal)](#-tasador-de-viviendas-regresión-lineal)
3. [🩺 Predicción de enfermedades (Random Forest)](#-predicción-de-enfermedades-random-forest)
4. [💬 Chatbot de Telegram](#-chatbot-de-telegram)
5. [✅ Buenas prácticas](#-buenas-prácticas)

---

## 🗂️ Estructura del repositorio

```
t3_ml/
├── 📁 data_load/
└── 📁 ml_models/
    ├── 💬 chatbot/
    │   └── bot.py                    # Chatbot de Telegram
    ├── 👁️ computer_vision/
    ├── 🏠 linear_regression/
    │   ├── ⚙️ backend/               # API con FastAPI
    │   │   ├── main.py
    │   │   ├── train.py
    │   │   ├── model/                # linear_model.joblib
    │   │   ├── Dockerfile
    │   │   └── requirements.txt
    │   └── 🖥️ frontend/              # Página web con Django
    │       ├── manage.py
    │       ├── config/
    │       └── tasador/
    │           ├── views.py
    │           ├── urls.py
    │           └── templates/tasador/index.html
    └── 🌲 random_forest/
        ├── 1.Crear_dataset.py
        ├── 2.Entrenar_modelo.py
        ├── 3.Predecir_enfermedad.py  # App Streamlit
        ├── data/
        └── models/
```

---

## 🏠 Tasador de Viviendas (Regresión lineal)

Predice el **precio de una vivienda en pesos colombianos (COP)** según su superficie en metros cuadrados. 💰

### 🧰 Tecnologías

| Parte | Herramientas |
|---|---|
| 🧠 Modelo | Python, NumPy, scikit-learn (`LinearRegression`), joblib |
| ⚙️ Backend | FastAPI, Uvicorn, Pydantic, Docker |
| 🖥️ Frontend | Django (solo sirve la página), HTML, CSS y JavaScript sin librerías externas |
| ☁️ Despliegue | Railway, GitHub, Gunicorn |

### 🧠 Modelo (`backend/train.py`)

1. 📊 Se definen los datos de entrenamiento: superficie (m²) y precio (COP).
2. 🏋️ Se entrena un modelo de regresión lineal con scikit-learn.
3. 💾 El modelo entrenado se guarda con joblib en `backend/model/linear_model.joblib`.

### ⚙️ API (`backend/main.py`)

| Método | Ruta | Descripción |
|---|---|---|
| `POST` | `/predict` | 🔮 Recibe `{"superficie_m2": 95}` y devuelve el precio estimado |
| `GET` | `/predictions` | 📋 Lista el historial de predicciones realizadas |

Ejemplo de respuesta de `POST /predict`:

```json
{
  "superficie_m2": 95,
  "precio_estimado": 950755555.56,
  "fecha": "2026-11-26T06:37:00"
}
```

📝 **Notas:**

- El historial se guarda en memoria, así que se borra al reiniciar el servidor.
- Tiene CORS configurado para permitir peticiones desde el frontend.
- La documentación interactiva queda en `/docs` (Swagger).

### 🖥️ Frontend (`frontend/`)

Página **responsive** con diseño propio (estilo editorial, colores crema y terracota 🎨). Permite ingresar el área, calcular el precio y ver las últimas 5 consultas.

- ⚡ Optimizada para **100 en Lighthouse**: sin librerías ni fuentes externas, íconos en SVG, buen contraste y etiquetas accesibles.
- 📱 Se adapta a celular y escritorio.
- 🔗 Se conecta a la API con `fetch` a los dos endpoints. La URL de la API se configura en la constante `API` dentro de `index.html`.
- 🪪 Incluye un footer con los datos de la autora.

### ▶️ Cómo ejecutarlo en local

Requisitos: Python 3.12 o superior 🐍

```bash
# Entorno virtual (desde la raíz del repositorio)
python3 -m venv .venv
source .venv/bin/activate

# 1️⃣ Entrenar el modelo (genera el .joblib)
python -m pip install numpy scikit-learn joblib matplotlib
python ml_models/linear_regression/backend/train.py

# 2️⃣ API (terminal 1)
cd ml_models/linear_regression/backend
python -m pip install fastapi uvicorn
uvicorn main:app --reload            # http://127.0.0.1:8000/docs

# 3️⃣ Frontend (terminal 2)
cd ml_models/linear_regression/frontend
python -m pip install django
python manage.py runserver 8001      # http://127.0.0.1:8001/
```

### 🚂 Despliegue en Railway

El repositorio mezcla varios proyectos, por lo que se crean **dos servicios** en Railway, cada uno con su **Root Directory**:

| Servicio | Root Directory | Comando de inicio |
|---|---|---|
| ⚙️ Backend (FastAPI) | `ml_models/linear_regression/backend` | `uvicorn main:app --host 0.0.0.0 --port $PORT` (o el `CMD` del Dockerfile) |
| 🖥️ Frontend (Django) | `ml_models/linear_regression/frontend` | `gunicorn config.wsgi --bind 0.0.0.0:$PORT` |

📌 **Puntos importantes:**

- El archivo `linear_model.joblib` debe estar subido a GitHub (no lo excluyas en `.gitignore`).
- Cada servicio necesita su propio `requirements.txt`.
- En el frontend: `ALLOWED_HOSTS = ["*"]` y `CSRF_TRUSTED_ORIGINS = ["https://*.up.railway.app"]`.
- Después de desplegar el backend, se cambia la constante `API` de `index.html` por la URL pública y se agrega la URL del frontend a `allow_origins` del CORS.
- En **Watch Paths** de cada servicio se limita el redespliegue a su carpeta, para que un cambio en otro proyecto no dispare un deploy innecesario.

### 🐛 Problemas comunes que resolvimos

| ❌ Error | 🔎 Causa | ✅ Solución |
|---|---|---|
| `ModuleNotFoundError: No module named 'numpy'` o `'joblib'` | Los paquetes estaban en otro intérprete de Python | Instalar con `python -m pip` dentro del entorno virtual |
| `Could not import module "main"` (uvicorn) | Se ejecutó desde otra carpeta | Entrar a `backend/` o usar `--app-dir` |
| `TemplateDoesNotExist` (Django) | La carpeta se llamaba `template` | Debe ser `tasador/templates/tasador/index.html` |
| `Railpack failed to prepare the build` | Railway construía desde la raíz del repo | Configurar el Root Directory del servicio |
| `The Dockerfile failed validation` | Error de sintaxis en el Dockerfile | Corregir el Dockerfile y volver a hacer push |

---

## 🩺 Predicción de enfermedades (Random Forest)

Proyecto de clasificación con **Random Forest** 🌲 sobre un dataset médico, con una interfaz en Streamlit ("Diagnóstico Clínico IA").

| Archivo | Función |
|---|---|
| 1️⃣ `1.Crear_dataset.py` | Genera el dataset médico (se guarda en `data/`) |
| 2️⃣ `2.Entrenar_modelo.py` | Entrena el modelo y lo guarda en `models/` |
| 3️⃣ `3.Predecir_enfermedad.py` | Aplicación Streamlit para predecir |

### ▶️ Cómo ejecutarlo

```bash
python -m pip install numpy pandas scikit-learn joblib streamlit
python ml_models/random_forest/1.Crear_dataset.py
python ml_models/random_forest/2.Entrenar_modelo.py
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

> 💡 Streamlit necesita el nombre del archivo con la extensión `.py` y la ruta tal como existe en el disco.

---

## 💬 Chatbot de Telegram

Chatbot de Telegram ubicado en `ml_models/chatbot/bot.py`. 📲

- 📚 **Librería usada:** _(completa aquí: por ejemplo `python-telegram-bot` o `pyTelegramBotAPI`)_
- 🎯 **Qué hace:** _(describe aquí los comandos y funciones del bot)_
- 🤖 **Nombre del bot en Telegram:** _(completa aquí)_

### ▶️ Cómo ejecutarlo

```bash
python -m pip install python-telegram-bot    # cambia por la librería que usaste
export TELEGRAM_TOKEN="tu_token_de_BotFather"
python ml_models/chatbot/bot.py
```

> 🔐 **Seguridad:** el token que entrega BotFather no debe escribirse en el código ni subirse a GitHub. Guárdalo en una variable de entorno o en un archivo `.env` que esté en el `.gitignore`. Si ya lo subiste por error, genera uno nuevo con `/revoke` en BotFather.

---

## ✅ Buenas prácticas

Archivo `.gitignore` recomendado:

```
.venv/
__pycache__/
*.pyc
.env
```

📦 Los archivos `.joblib` de los modelos **sí** se suben, porque la API los necesita para arrancar.

---

<div align="center">

Hecho con 💙 por **Luna Aguas Mejía** · Ficha 3494620

</div>