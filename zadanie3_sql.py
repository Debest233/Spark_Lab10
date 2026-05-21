import os
import sys
from pyspark.sql import SparkSession

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

# Inicjalizacja sesji Spark
spark = SparkSession.builder \
    .appName("SparkSQL_WielokrotneZapytania") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

print("\nRozpoczynam Zadanie 3")

df_klienci = spark.read.csv("klienci.csv", header=True, inferSchema=True)
df_transakcje = spark.read.parquet("transakcje.parquet")

df_klienci.createOrReplaceTempView("klienci")
df_transakcje.createOrReplaceTempView("transakcje")

# Filtrowanie (WHERE) i złączenie (JOIN)
zapytanie_1 = """
    SELECT k.imie, k.miasto, t.kategoria, t.kwota 
    FROM klienci k
    JOIN transakcje t ON k.id_klienta = t.id_klienta
    WHERE t.kwota > 100
"""
print("\n1. Wynik zapytania (JOIN i WHERE - Klienci z transakcjami powyżej 100 PLN):")
spark.sql(zapytanie_1).show()

# Grupowanie (GROUP BY) i agregacje (COUNT, SUM)
zapytanie_2 = """
    SELECT kategoria, COUNT(id_transakcji) as liczba_transakcji, SUM(kwota) as suma_przychodow
    FROM transakcje
    GROUP BY kategoria
"""
print("\n2. Wynik zapytania (GROUP BY, SUM, COUNT - Podsumowanie kategorii sprzedaży):")
spark.sql(zapytanie_2).show()

# Zapytanie mieszane do zapisu (JOIN, GROUP BY, AVG)
zapytanie_3 = """
    SELECT k.miasto, AVG(t.kwota) as srednia_transakcja
    FROM klienci k
    JOIN transakcje t ON k.id_klienta = t.id_klienta
    GROUP BY k.miasto
"""
print("\n3. Wynik zapytania do zapisu (Średnia wartość transakcji na miasto):")
wynik_df = spark.sql(zapytanie_3)
wynik_df.show()

# Zapis wyniku ostatniego zapytania do pliku CSV
output_file = "srednia_miasta.csv"
wynik_df.toPandas().to_csv(output_file, index=False)
print(f"Pomyślnie zapisano wyniki Zapytania 3 do pliku: {output_file}")

spark.stop()