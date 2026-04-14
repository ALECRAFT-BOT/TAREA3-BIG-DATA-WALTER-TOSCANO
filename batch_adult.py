from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim
import pandas as pd
import matplotlib.pyplot as plt

# 1. Iniciar sesión de Spark
spark = SparkSession.builder \
    .appName("AdultDatasetBatchEDA") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

print("--- CARGANDO DATOS ---")
# El dataset no tiene encabezados, así que definimos las columnas manualmente
columns = ["age", "workclass", "fnlwgt", "education", "education_num", 
           "marital_status", "occupation", "relationship", "race", "sex", 
           "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"]

# Cargar el CSV 
df = spark.read.csv("adult.csv", header=False, inferSchema=True)
for i, col_name in enumerate(columns):
    df = df.withColumnRenamed(f"_c{i}", col_name)

# 2. Limpieza de Datos 
print("--- LIMPIEZA DE DATOS ---")
# Los datos de UCI suelen tener espacios al inicio y valores perdidos marcados como ' ?'
# Vamos a limpiar los espacios de la columna 'income' y 'education'
df_cleaned = df.withColumn("income", trim(col("income"))) \
               .withColumn("education", trim(col("education"))) \
               .withColumn("workclass", trim(col("workclass")))

# Filtrar filas que tengan datos faltantes ('?') en la clase de trabajo
df_cleaned = df_cleaned.filter(col("workclass") != "?")

# 3. Transformación y Análisis Exploratorio (EDA) 
print("--- ANÁLISIS EXPLORATORIO (EDA) ---")
# Pregunta de negocio: ¿Cuál es el promedio de edad y horas de trabajo según el nivel de ingresos?
eda_ingresos = df_cleaned.groupBy("income") \
                         .agg({"age": "avg", "hours_per_week": "avg", "*": "count"}) \
                         .withColumnRenamed("avg(age)", "Promedio_Edad") \
                         .withColumnRenamed("avg(hours_per_week)", "Promedio_Horas_Semana") \
                         .withColumnRenamed("count(1)", "Total_Personas")

print("Estadísticas por nivel de ingresos:")
eda_ingresos.show()

# Pregunta de negocio: ¿Cómo afecta la educación a la probabilidad de ganar >50K?
eda_educacion = df_cleaned.filter(col("income") == ">50K") \
                          .groupBy("education") \
                          .count() \
                          .orderBy(col("count").desc())

print("Top niveles educativos que ganan >50K:")
eda_educacion.show(5)

# 4. Visualización de Resultados 
print("--- VISUALIZACIÓN ---")
# Para graficar, convertimos un DataFrame agregado pequeño a Pandas
pd_educacion = eda_educacion.limit(10).toPandas()

plt.figure(figsize=(10, 6))
plt.bar(pd_educacion['education'], pd_educacion['count'], color='skyblue')
plt.title('Top 10 Niveles Educativos con ingresos >50K')
plt.xlabel('Nivel Educativo')
plt.ylabel('Cantidad de Personas')
plt.xticks(rotation=45)
plt.tight_layout()

# Guardar la gráfica como imagen para mostrarla en el informe/video
plt.savefig('grafica_educacion_ingresos.png')
print("Gráfica guardada exitosamente como 'grafica_educacion_ingresos.png'.")

spark.stop()