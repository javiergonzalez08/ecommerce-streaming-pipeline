import os
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-11"

from pyspark.sql import SparkSession

import findspark
findspark.init()


# Crear la sesión de Spark
spark = SparkSession.builder \
    .appName("ETL Ecommerce") \
    .getOrCreate()

# Ruta del archivo CSV
ruta_csv = r"C:\Users\Dell\Documents\Proyecto Final BD\ecommerce_clean_sample.csv"

# Leer el CSV
df = spark.read.option("header", True).csv(ruta_csv)

# Mostrar el esquema de las columnas
df.printSchema()
