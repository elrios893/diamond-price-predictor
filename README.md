# 💎 Diamond Price Predictor

Aplicación web para predecir el precio de diamantes usando Machine Learning. Desarrollado con Flask y scikit-learn, este proyecto utiliza un modelo Gradient Boosting Regressor entrenado con el dataset de diamantes para estimar precios basándose en características físicas y categóricas.

## 🚀 Características

- **Predicción en tiempo real**: API REST que predice precios de diamantes instantáneamente
- **Interfaz web intuitiva**: Frontend simple y elegante para interactuar con el modelo
- **Modelo robusto**: Gradient Boosting Regressor con preprocesamiento completo
- **Dockerizado**: Fácil despliegue con contenedores Docker
- **Escalado de datos**: Normalización de features numéricas y one-hot encoding para categóricas

## 📊 Dataset

El modelo fue entrenado con el dataset **Diamonds** que contiene información de más de 53,000 diamantes con las siguientes características:

### Features Numéricas:
- `carat`: Peso del diamante (0.2 - 5.01)
- `depth`: Profundidad total como porcentaje
- `table`: Ancho de la parte superior relativo al punto más ancho
- `x`: Longitud en mm
- `y`: Ancho en mm
- `z`: Profundidad en mm

### Features Categóricas:
- `cut`: Calidad del corte (Fair, Good, Very Good, Premium, Ideal)
- `color`: Color del diamante (D a J, siendo D el mejor)
- `clarity`: Claridad del diamante (I1, SI2, SI1, VS2, VS1, VVS2, VVS1, IF)

### Target:
- `price`: Precio en dólares USD ($326 - $18,823)

## 🛠️ Tecnologías

- **Python 3.11**
- **Flask**: Framework web para la API
- **scikit-learn**: Machine Learning y preprocesamiento
- **TensorFlow**: Deep Learning (opcional/experimental)
- **Pandas & NumPy**: Manipulación y análisis de datos
- **Joblib**: Serialización de modelos
- **Docker**: Containerización

## 📋 Requisitos

```bash
Python 3.11+
pip
Docker (opcional)
```

## 🔧 Instalación

### Opción 1: Instalación Local

1. **Clonar el repositorio**
```bash
git clone <tu-repositorio>
cd Trabajo#1
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python api.py
```

La aplicación estará disponible en `http://localhost:5000`

### Opción 2: Docker

1. **Construir la imagen**
```bash
docker build -t diamond-predictor .
```

2. **Ejecutar el contenedor**
```bash
docker run -p 5000:5000 diamond-predictor
```

La aplicación estará disponible en `http://localhost:5000`

## 💻 Uso

### Interfaz Web

1. Accede a `http://localhost:5000`
2. Completa el formulario con las características del diamante:
   - Carat (quilates)
   - Depth (profundidad)
   - Table (tabla)
   - Dimensiones (x, y, z)
   - Cut (calidad del corte)
   - Color
   - Clarity (claridad)
3. Haz clic en "Predecir Precio"
4. Obtén la predicción del precio estimado


## 📁 Estructura del Proyecto

```
.
├── api.py                      # Aplicación Flask principal
├── api-respaldo.py             # Backup de la API
├── seguimiento_1.ipynb         # Notebook con análisis exploratorio y entrenamiento
├── Dockerfile                  # Configuración de Docker
├── requirements.txt            # Dependencias de Python
├── diamonds.csv                # Dataset de diamantes
├── best_gbr_model.pkl          # Modelo entrenado
├── scaler.pkl                  # Scaler para features numéricas
├── scaler_price.pkl            # Scaler para el precio (target)
├── categorical_columns.json    # Columnas categóricas después de one-hot encoding
├── numerical_columns.json      # Columnas numéricas
├── static/                     # Archivos estáticos (CSS, imágenes)
│   ├── style.css
│   └── img/
└── templates/                  # Plantillas HTML
    └── index.html
```

## 🧠 Modelo

El modelo utilizado es un **Gradient Boosting Regressor** con las siguientes características:

- **Preprocesamiento**:
  - Transformación logarítmica del precio target
  - StandardScaler para features numéricas
  - One-hot encoding para features categóricas
  
- **Métricas de evaluación**:
  - R² Score
  - RMSE (Root Mean Squared Error)
  - MAE (Mean Absolute Error)

Los detalles completos del entrenamiento, análisis exploratorio y comparación de modelos se encuentran en el notebook [seguimiento_1.ipynb](seguimiento_1.ipynb).

## 🐛 Solución de Problemas

### Error al cargar el modelo
```bash
# Verifica que todos los archivos .pkl estén en el directorio raíz
ls *.pkl
```

### Error con las dependencias
```bash
# Reinstala las dependencias
pip install --upgrade -r requirements.txt
```

### Puerto ocupado
```bash
# Cambia el puerto en api.py o mata el proceso que usa el puerto 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

## 📄 Licencia

Este proyecto fue desarrollado como parte del curso de Inteligencia Artificial II - IUE.

## 👥 Autor

**Juan Pablo Rios Ortiz**
- Universidad: IUE
- Curso: Inteligencia Artificial II
- Semestre: 2025-2

## 🙏 Recursos

- Dataset de diamantes proporcionado por [Kaggle](https://www.kaggle.com/datasets/shivam2503/diamonds)

---

⭐ Si te gustó este proyecto, no olvides darle una estrella!
