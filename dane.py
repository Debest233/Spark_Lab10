import pandas as pd

print("Generowanie plików do laboratorium...")

# 1. Tworzenie pliku Parquet (Transakcje)
df_transakcje = pd.DataFrame({
    "id_transakcji": [1, 2, 3, 4, 5, 6, 7],
    "id_klienta": [101, 102, 101, 103, 104, 102, 105],
    "kwota": [150.50, 200.00, 50.00, 1200.99, 300.00, 45.50, 800.00],
    "kategoria": ["Elektronika", "AGD", "Książki", "Elektronika", "Dom", "Książki", "AGD"]
})
df_transakcje.to_parquet("transakcje.parquet", index=False)
print("Utworzono: transakcje.parquet")

# 2. Tworzenie pliku CSV (Klienci)
df_klienci = pd.DataFrame({
    "id_klienta": [101, 102, 103, 104, 105],
    "imie": ["Jan", "Anna", "Piotr", "Katarzyna", "Michal"],
    "wiek": [34, 28, 45, 23, 38],
    "miasto": ["Bydgoszcz", "Warszawa", "Bydgoszcz", "Krakow", "Poznan"]
})
df_klienci.to_csv("klienci.csv", index=False)
print("Utworzono: klienci.csv")