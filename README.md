# Análisis de Datos Masivos: Procesamiento Batch con Apache Spark (Tarea 3)

Este repositorio contiene la implementación técnica del procesamiento por lotes (batch) utilizando Apache Spark y Python (PySpark), como parte de la Tarea 3 del curso de Big Data de la UNAD.

## 📝 Descripción de la solución

El proyecto se enfoca en el análisis del dataset "Adult" proveniente del repositorio UCI Machine Learning. El objetivo principal es identificar factores demográficos y laborales (educación, edad y horas de trabajo) que influyen en los niveles de ingresos superiores a los $50,000 USD anuales.

La solución realiza las siguientes fases:

- **Ingesta:** carga de datos crudos en formato CSV sin encabezados.
- **Limpieza:** tratamiento de espacios en blanco (trim) y filtrado de valores desconocidos (`?`).
- **Análisis Exploratorio (EDA):** agregaciones para calcular promedios de edad y horas por nivel de ingreso.
- **Visualización:** generación de gráficas para la interpretación de resultados.

## 🛠️ Requisitos técnicos

- Sistema operativo: Linux (Ubuntu 22.04 LTS recomendado)
- Python 3.10+
- Apache Spark 3.x
- Librerías Python: `pyspark`, `pandas`, `matplotlib`

> Si el entorno no está configurado, asegúrate de instalar Spark y las librerías Python antes de ejecutar el script.

## 🚀 Instrucciones de ejecución

1. Clona el repositorio:

```bash
git clone https://github.com/tu-usuario/nombre-del-repo.git
cd nombre-del-repo
```

2. Descarga el conjunto de datos desde UCI:

```bash
wget https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data -O adult.csv
```

3. Ejecuta el procesamiento con Spark:

```bash
spark-submit batch_adult.py
```

## 📦 Dependencias Python

Puedes instalar las dependencias necesarias con:

```bash
pip install pyspark pandas matplotlib
```

## 📊 Resultados obtenidos

Al finalizar la ejecución, el sistema generará:

- Salida por consola con estadísticas de ingreso, edad y horas trabajadas.
- Archivo de imagen: `grafica_educacion_ingresos.png` con la distribución visual del análisis.

## 📂 Estructura del proyecto

- `batch_adult.py`: script principal de procesamiento PySpark.
- `README.md`: documentación del proyecto.
- `grafica_educacion_ingresos.png`: resultado visual generado tras la ejecución.

## 📌 Notas

- El script asume que `adult.csv` está en el mismo directorio que `batch_adult.py`.
- El dataset se descarga desde UCI y se guarda localmente como `adult.csv`.
