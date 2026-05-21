import os
import sys
from pyspark.sql import SparkSession

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

# Inicjalizacja sesji Spark
spark = SparkSession.builder \
    .appName("SparkSQL_CSV") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

print("\nRozpoczynam Zadanie 2")

# Wczytanie pliku CSV do DataFrame
df_csv = spark.read.csv("klienci.csv", header=True, inferSchema=True)

# Rejestracja jako widok tymczasowy
nazwa_tabeli = "klienci_widok"
df_csv.createOrReplaceTempView(nazwa_tabeli)
print(f"Zarejestrowano widok SQL o nazwie: '{nazwa_tabeli}'")

print("\nWykonuję zapytanie: SELECT * FROM klienci_widok LIMIT 3")
wynik_sql = spark.sql("SELECT * FROM klienci_widok LIMIT 3")

wynik_sql.show()

spark.stop()