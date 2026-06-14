# 📚 Guía de Estudio: Generative AI for Data Professionals
> **Skill Path:** 10 Cursos | ⏱ Est. 4 horas | IA First Engineering

---

## 🎯 Objetivo del Path
Automatizar y acelerar tareas repetitivas de datos usando GenAI para: crear datos sintéticos, hacer ingeniería de features, consultar datos con lenguaje natural y desarrollar un portafolio profesional de datos.

---

## CURSO 01 — Creating Synthetic Datasets

### ¿Qué es?
Datos sintéticos son datos generados artificialmente que imitan las propiedades estadísticas de datos reales, sin exponer información sensible real.

### ¿Para qué sirve en Data Science?
- Cuando tienes **pocos datos reales** para entrenar modelos
- Para **proteger privacidad** (ej: datos médicos o financieros)
- Para **balancear clases** en datasets desbalanceados
- Para hacer **pruebas** sin usar datos de producción

### Técnicas principales
| Técnica | Descripción | Cuándo usar |
|---|---|---|
| **Prompt a LLM** | Pedirle a ChatGPT/Claude que genere filas de datos | Datos simples, texto |
| **SMOTE** | Genera ejemplos sintéticos interpolando entre ejemplos reales | Datos tabulares desbalanceados |
| **GANs** | Redes generativas adversariales | Imágenes, datos complejos |
| **MOSTLY AI / Gretel** | Herramientas especializadas en datos sintéticos | Producción |

### Ejemplo práctico con LLM
```python
import openai
import pandas as pd
import json

client = openai.OpenAI(api_key="TU_API_KEY")

prompt = """
Genera 10 filas de datos de clientes de e-commerce en formato JSON con estas columnas:
- customer_id (int)
- name (string)
- email (string)
- age (int, entre 18-65)
- total_spent (float, entre 50-5000)
- country (string, países latinoamericanos)
- last_purchase_days_ago (int, entre 1-365)

Responde SOLO con un array JSON válido, sin explicación.
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

data = json.loads(response.choices[0].message.content)
df = pd.DataFrame(data)
print(df.head())
```

### Consideraciones éticas
- Los datos sintéticos NO deben poder reidentificar personas reales
- Documentar siempre que un dataset es sintético
- Validar que las distribuciones estadísticas sean realistas

---

## CURSO 02 — Data Portfolio Development

### ¿Qué es un portafolio de datos?
Una colección pública de proyectos que demuestran tus habilidades como profesional de datos. Normalmente en **GitHub** con notebooks de Jupyter, README detallados y visualizaciones.

### Cómo usar GenAI para el portafolio
- **Generar ideas de proyectos**: "Dame 10 ideas de proyectos de data science con datasets públicos sobre..."
- **Mejorar READMEs**: "Mejora este README para que sea más profesional y claro..."
- **Generar código base**: "Crea un notebook de EDA para un dataset de ventas..."
- **Crear visualizaciones**: "Escribe código Python para graficar la distribución de..."

### Estructura recomendada de un proyecto de portafolio
```
mi-proyecto/
├── README.md          ← Descripción, objetivo, hallazgos clave
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_modeling.ipynb
├── data/
│   ├── raw/
│   └── processed/
├── src/               ← Funciones reutilizables
└── requirements.txt
```

### Prompt para generar un README con GenAI
```
Eres un data scientist senior. Crea un README.md profesional para un proyecto llamado:
"Análisis de Churn de Clientes en Telecom"

Incluye:
- Descripción del problema
- Objetivo del proyecto
- Dataset usado
- Metodología
- Resultados clave (inventa métricas realistas)
- Tecnologías usadas: Python, Pandas, Scikit-learn, Matplotlib
- Instrucciones de instalación
- Estructura de carpetas
```

---

## CURSO 03 — Building Data Science Skills

### Conceptos clave
GenAI actúa como un **tutor personal** y **par programador** que te ayuda a:

1. **Aprender conceptos**: "Explícame qué es la regresión logística como si tuviera 15 años"
2. **Debuggear código**: Pegar el error + código y pedir la solución
3. **Revisar código**: "Revisa este código y sugiere mejoras de eficiencia"
4. **Aprender nuevas librerías**: "Muéstrame cómo usar Polars para hacer lo mismo que haría con Pandas"

### Ejemplo: Usando GenAI para aprender
```python
# Prompt para generar ejercicios de práctica
prompt = """
Soy un analista de datos aprendiendo Python. 
Crea 5 ejercicios prácticos de dificultad media sobre:
- Manipulación de DataFrames con Pandas
- Cada ejercicio debe tener: descripción, código de setup con datos de ejemplo, y la solución oculta en comentarios
"""
```

### Habilidades que GenAI potencia (no reemplaza)
- Pensamiento crítico sobre los datos
- Interpretación de resultados de negocio
- Formulación de las preguntas correctas
- Comunicación de insights a stakeholders

---

## CURSO 04 — Data Analysis with GenAI

### El workflow de análisis aumentado por IA
```
1. Carga de datos → GenAI sugiere primeros pasos de EDA
2. Limpieza → GenAI detecta anomalías y sugiere correcciones  
3. Exploración → GenAI genera código de visualización
4. Insights → GenAI resume hallazgos en lenguaje natural
5. Reporte → GenAI redacta conclusiones ejecutivas
```

### Ejemplo: EDA automatizado
```python
import pandas as pd
import openai

df = pd.read_csv("ventas.csv")

# Describir el dataset al LLM
descripcion = f"""
Dataset shape: {df.shape}
Columnas: {list(df.columns)}
Tipos de datos: {df.dtypes.to_dict()}
Valores nulos: {df.isnull().sum().to_dict()}
Estadísticas: {df.describe().to_dict()}
"""

prompt = f"""
Eres un data analyst senior. Analiza este dataset de ventas y dime:
1. Qué análisis exploratorios prioritarios realizarías
2. Qué problemas de calidad de datos detectas
3. Qué preguntas de negocio podrías responder con estos datos
4. Qué visualizaciones recomiendas

Información del dataset:
{descripcion}
"""

# Enviar al LLM y obtener recomendaciones
```

### Herramientas populares
- **Julius AI**: Análisis con lenguaje natural directamente
- **Code Interpreter (ChatGPT)**: Análisis + visualizaciones automáticas
- **Pandas AI**: Librería para hacer queries en lenguaje natural sobre DataFrames

```python
# Ejemplo con PandasAI
from pandasai import SmartDataframe
from pandasai.llm import OpenAI

llm = OpenAI(api_token="TU_KEY")
df_smart = SmartDataframe(df, config={"llm": llm})

# Pregunta en lenguaje natural
resultado = df_smart.chat("¿Cuáles son los 5 productos más vendidos en Q3?")
print(resultado)
```

---

## CURSO 05 — Querying Data with GenAI

### Text-to-SQL: El concepto central
Convertir **lenguaje natural** → **queries SQL** usando LLMs.

### Sin GenAI vs Con GenAI
```sql
-- Usuario quiere saber: "top 5 clientes que más gastaron el último mes"

-- SIN GenAI: el usuario debe saber SQL
SELECT customer_name, SUM(amount) as total
FROM orders
WHERE order_date >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
GROUP BY customer_name
ORDER BY total DESC
LIMIT 5;

-- CON GenAI: el usuario escribe en lenguaje natural y el LLM genera el SQL
```

### Implementación básica con LangChain
```python
from langchain_community.utilities import SQLDatabase
from langchain.chains import create_sql_query_chain
from langchain_openai import ChatOpenAI

# Conectar a la base de datos
db = SQLDatabase.from_uri("sqlite:///ecommerce.db")

# Crear el LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Crear la cadena de generación de SQL
chain = create_sql_query_chain(llm, db)

# Generar SQL desde lenguaje natural
query = chain.invoke({
    "question": "Dame los 5 clientes que más gastaron en el último mes"
})
print(query)
# OUTPUT: SELECT customer_name, SUM(amount) FROM orders 
#         WHERE order_date >= ... GROUP BY ... ORDER BY ... LIMIT 5
```

### Técnica de Grounding (inyección de schema)
```python
# Proporcionar el schema al LLM para mayor precisión
schema = """
Tabla: customers (id, name, email, country, created_at)
Tabla: orders (id, customer_id, product_id, amount, order_date, status)  
Tabla: products (id, name, category, price, stock)
"""

prompt = f"""
Dado este schema de base de datos:
{schema}

Genera el SQL para: "¿Cuántos clientes de México hicieron más de 3 compras este año?"
Responde SOLO con el SQL, sin explicación.
"""
```

---

## CURSO 06 — Preparing Data with GenAI

### Tareas de preparación de datos que GenAI acelera

| Tarea | Tiempo sin IA | Con IA |
|---|---|---|
| Detección de outliers | 2-3 horas | 15 min |
| Imputación de nulos | 1-2 horas | 10 min |
| Normalización/Encoding | 1 hora | 5 min |
| Documentación del pipeline | 3-4 horas | 20 min |

### Ejemplo: Limpieza asistida por IA
```python
import pandas as pd
import openai

df = pd.read_csv("datos_sucios.csv")

# Detectar problemas con GenAI
muestra = df.head(10).to_string()
estadisticas = df.describe().to_string()
nulos = df.isnull().sum().to_string()

prompt = f"""
Analiza estos datos y proporciona código Python para limpiarlos.

Muestra de datos:
{muestra}

Estadísticas:
{estadisticas}

Valores nulos por columna:
{nulos}

Problemas a resolver y código de limpieza para cada uno:
"""

# El LLM generará código específico de limpieza
```

### Self-healing de pipelines
```python
import sqlite3

def ejecutar_con_autocorrección(query, db_path, llm_client, intentos=3):
    """Ejecuta un query SQL y si falla, pide al LLM que lo corrija."""
    for i in range(intentos):
        try:
            conn = sqlite3.connect(db_path)
            resultado = pd.read_sql_query(query, conn)
            return resultado
        except Exception as error:
            if i == intentos - 1:
                raise error
            
            # Pedir al LLM que corrija el error
            prompt = f"""
            Este SQL falló con el error: {error}
            
            SQL original: {query}
            
            Proporciona el SQL corregido. Solo el SQL, sin explicación.
            """
            response = llm_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            query = response.choices[0].message.content.strip()
    
    return None
```

---

## CURSO 07 — Managing Modern Databases

### Tipos de bases de datos en el contexto de GenAI

| Tipo | Ejemplos | Uso con GenAI |
|---|---|---|
| **Relacional (SQL)** | PostgreSQL, SQLite, MySQL | Text-to-SQL, análisis |
| **Vector DB** | Pinecone, ChromaDB, Weaviate | RAG, búsqueda semántica |
| **NoSQL** | MongoDB, Redis | Caché de respuestas LLM |
| **Data Warehouse** | BigQuery, Snowflake | Análisis a gran escala |

### Vector Databases: El concepto clave
```python
import chromadb
from chromadb.utils import embedding_functions

# Crear una base de datos vectorial local
client = chromadb.PersistentClient(path="./mi_vectordb")

# Función de embeddings
openai_ef = embedding_functions.OpenAIEmbeddingFunction(
    api_key="TU_KEY",
    model_name="text-embedding-ada-002"
)

# Crear colección
collection = client.create_collection(
    name="documentos_empresa",
    embedding_function=openai_ef
)

# Añadir documentos
collection.add(
    documents=[
        "El producto A tiene un precio de $50 y disponibilidad inmediata",
        "La política de devoluciones es de 30 días sin preguntas",
        "Los envíos internacionales tardan entre 5-10 días hábiles"
    ],
    ids=["doc1", "doc2", "doc3"]
)

# Buscar semánticamente
resultados = collection.query(
    query_texts=["¿Cuánto cuesta el producto?"],
    n_results=2
)
print(resultados)
```

---

## CURSO 08 — Feature Engineering

### Feature Engineering con GenAI
Crear nuevas variables (features) a partir de datos existentes para mejorar modelos de ML.

### Tipos de features que GenAI puede ayudar a crear

```python
import pandas as pd
import openai

df = pd.read_csv("clientes.csv")

# 1. Features temporales automáticas
df['last_purchase'] = pd.to_datetime(df['last_purchase'])
df['dias_desde_compra'] = (pd.Timestamp.now() - df['last_purchase']).dt.days
df['mes_ultima_compra'] = df['last_purchase'].dt.month
df['es_fin_de_semana'] = df['last_purchase'].dt.dayofweek >= 5

# 2. Features de texto con LLM (sentiment, categorías, etc.)
def extraer_sentimiento(texto, cliente_openai):
    response = cliente_openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Clasifica el sentimiento de esta reseña como: positivo, neutral, negativo. Solo responde con una palabra.\n\nReseña: {texto}"
        }]
    )
    return response.choices[0].message.content.strip()

# 3. Pedir ideas de features al LLM
prompt = f"""
Tengo un dataset de clientes de e-commerce con estas columnas:
{list(df.columns)}

Sugiere 10 nuevas features que podría crear para predecir si un cliente hará churn (abandonará la plataforma).
Para cada feature, indica:
- Nombre de la feature
- Cómo calcularla
- Por qué sería útil para predecir churn
"""
```

### Automated Feature Engineering
```python
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer

def pipeline_features_con_ia(df, target_col, llm_client):
    """
    Pipeline que usa IA para sugerir transformaciones
    y las aplica automáticamente.
    """
    # 1. Pedir sugerencias al LLM
    info_df = {
        "columnas": list(df.columns),
        "tipos": df.dtypes.to_dict(),
        "nulos": df.isnull().sum().to_dict(),
        "target": target_col
    }
    
    # 2. Aplicar transformaciones sugeridas
    df_engineered = df.copy()
    
    # Encoding automático de variables categóricas
    categoricas = df.select_dtypes(include=['object']).columns
    le = LabelEncoder()
    for col in categoricas:
        if col != target_col:
            df_engineered[col] = le.fit_transform(df[col].astype(str))
    
    # Escalado de numéricas
    numericas = df.select_dtypes(include=['float64', 'int64']).columns
    scaler = StandardScaler()
    df_engineered[numericas] = scaler.fit_transform(df[numericas])
    
    return df_engineered
```

---

## CURSO 09 — Model Evaluation with GenAI

### Métricas de evaluación y cómo interpretarlas con IA

```python
from sklearn.metrics import classification_report, confusion_matrix
import openai

# Después de entrenar tu modelo...
y_pred = modelo.predict(X_test)
report = classification_report(y_test, y_pred)

# Pedir interpretación al LLM
prompt = f"""
Eres un data scientist senior. Interpreta este reporte de clasificación
de un modelo de predicción de churn de clientes y explica:

1. ¿Qué tan bien está funcionando el modelo?
2. ¿En qué clase comete más errores y por qué importa?
3. ¿Qué métrica debería priorizar el negocio y por qué?
4. ¿Qué mejoras sugerirías?

Reporte:
{report}

Explica en términos que entienda un gerente de negocios (sin tecnicismos).
"""
```

### Tipos de métricas por tipo de problema

| Problema | Métricas clave | Cuándo usar cada una |
|---|---|---|
| Clasificación binaria | Accuracy, Precision, Recall, F1, AUC-ROC | Recall si el costo de falsos negativos es alto |
| Clasificación multiclase | Macro/Micro F1, Confusion Matrix | Macro si las clases son desbalanceadas |
| Regresión | MAE, RMSE, R² | RMSE si los outliers importan |
| Clustering | Silhouette Score, Inertia | Silhouette para comparar número de clusters |

---

## CURSO 10 — Visualizing Data with GenAI

### Generación de visualizaciones con IA

```python
import matplotlib.pyplot as plt
import seaborn as sns
import openai

# Describir qué quieres visualizar
prompt = """
Genera código Python con matplotlib y seaborn para:
- Un dashboard de 4 gráficos (2x2) para un dataset de ventas e-commerce
- Gráfico 1: Ventas totales por mes (línea temporal)
- Gráfico 2: Top 10 productos más vendidos (barras horizontales)
- Gráfico 3: Distribución de edades de clientes (histograma con KDE)
- Gráfico 4: Heatmap de correlaciones de variables numéricas

Usa colores profesionales, títulos descriptivos y labels claros.
El DataFrame se llama 'df' y tiene columnas: fecha, producto, cantidad, precio, cliente_edad, cliente_pais
"""

# El LLM genera el código completo de visualización
```

### Herramientas de visualización con IA integrada
- **Tableau Pulse**: Insights automáticos en lenguaje natural
- **Power BI Copilot**: Genera gráficos desde preguntas en texto
- **Julius AI**: Visualizaciones desde descripciones en lenguaje natural
- **Matplotlib + LLM**: Generación de código de visualización

---

## 📝 Resumen de Conceptos Clave para el Examen

### Términos que debes dominar

| Término | Definición corta |
|---|---|
| **Grounding** | Dar contexto específico (schema, docs) al LLM para mejorar respuestas |
| **RAG** | Retrieval-Augmented Generation: buscar info relevante antes de responder |
| **Self-healing** | El sistema detecta errores y se autocorrige automáticamente |
| **Synthetic Data** | Datos artificiales que imitan propiedades estadísticas de datos reales |
| **Feature Engineering** | Crear nuevas variables útiles para modelos de ML |
| **Text-to-SQL** | Convertir lenguaje natural en queries SQL usando LLMs |
| **Vector DB** | Base de datos que almacena embeddings para búsqueda semántica |
| **Embedding** | Representación numérica de texto para capturar su significado |
| **Prompt Engineering** | Técnica de diseñar instrucciones efectivas para LLMs |
| **LangChain** | Framework Python para construir aplicaciones con LLMs |

### Preguntas frecuentes de examen

**¿Por qué usar datos sintéticos?**
Para privacidad, cuando hay pocos datos, para balancear clases y para pruebas seguras.

**¿Qué es grounding en el contexto de Text-to-SQL?**
Proporcionar el schema de la base de datos al LLM para que genere SQL preciso y válido.

**¿Cuál es la diferencia entre augmentación y automatización?**
Augmentación: IA asiste al humano. Automatización: IA realiza la tarea sola.

**¿Qué hace un loop de self-healing?**
Detecta cuando una operación (como un SQL query) falla, y usa el LLM para corregir el error automáticamente y reintentar.

**¿Para qué sirven los Vector Stores?**
Para guardar documentos como vectores numéricos y hacer búsqueda semántica (encontrar documentos similares por significado, no por palabras exactas).

---

## 🛠 Stack Tecnológico del Curso

```
Python 3.10+
├── openai / anthropic     → Acceso a LLMs
├── langchain              → Orquestación de LLMs
├── pandas                 → Manipulación de datos
├── scikit-learn           → Machine Learning
├── streamlit              → Interfaces web rápidas
├── sqlite3                → Base de datos local
├── chromadb               → Vector database local
├── matplotlib / seaborn   → Visualizaciones
└── jupyter                → Notebooks de desarrollo
```

---

*Guía preparada para el examen del path "Generative AI for Data Professionals" - IA First Engineering*
