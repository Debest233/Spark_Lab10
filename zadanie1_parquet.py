import os
import sys
from pyspark.sql import SparkSession

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

# Inicjalizacja sesji Spark SQL
spark = SparkSession.builder \
    .appName("SparkSQL_Parquet") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("\nRozpoczynam Zadanie 1")

# Wczytanie pliku Parquet do DataFrame
df_parquet = spark.read.parquet("transakcje.parquet")

# Wyświetlenie schematu i danych
print("\nSchemat danych z pliku Parquet:")
df_parquet.printSchema()

print("Zawartość DataFrame (Transakcje):")
df_parquet.show()

spark.stop()