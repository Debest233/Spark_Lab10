# Laboratorium 10 - Analiza danych w Spark SQL


## Cel ćwiczenia

Celem ćwiczenia jest zapoznanie się z Spark SQL; wykonywanie zapytań SQL bezpośrednio na DataFrame lub na plikach zapisanych w formacie Parquet, CSV itd. obsługiwanych przez Spark.


## Przebieg prac

### Zadanie 1: Przygotowanie środowiska i ładowanie pliku Parquet

W pierwszej części przygotowano środowisko pracy oraz utworzono przykładowe dane testowe (`transakcje` i `klienci`). Następnie uruchomiono sesję Spark i wczytano plik `transakcje.parquet` do obiektu DataFrame.

Na końcu wyświetlono schemat danych za pomocą funkcji `printSchema()` oraz podgląd danych przy użyciu `show()`.

**Zrzut ekranu - Wynik Zadania 1:**

![Wynik działania zadania 1](zad3_parquet.png)

---

### Zadanie 2: Ładowanie danych CSV i tworzenie widoku tabelarycznego

W kolejnym kroku wczytano plik `klienci.csv`. Użyto parametrów:
- `header=True` – odczyt nagłówków kolumn,
- `inferSchema=True` – automatyczne rozpoznawanie typów danych.

Następnie DataFrame został zarejestrowany jako tymczasowy widok za pomocą funkcji `createOrReplaceTempView()`. Dzięki temu możliwe było wykonywanie zapytań SQL bezpośrednio na danych.

Na końcu wykonano proste zapytanie SQL wyświetlające kilka rekordów z tabeli.

**Zrzut ekranu - Wynik Zadania 2:**

![Wynik działania zadania 2](zad2_csv.png)

---

### Zadanie 3: Tworzenie zapytań Spark SQL

W ostatnim zadaniu oba zbiory danych zostały zarejestrowane jako widoki tymczasowe. Następnie wykonano kilka zapytań SQL łączących dane z obu tabel.

Wykonane operacje obejmowały:
- połączenie tabel przy użyciu `JOIN`,
- filtrowanie danych za pomocą `WHERE`,
- grupowanie wyników przez `GROUP BY`,
- użycie funkcji agregujących takich jak `COUNT`, `SUM` i `AVG`.

Na końcu wynik jednego z zapytań został zapisany do pliku na dysku.

**Zrzut ekranu - Wyniki Zadania 3:**

![Wyniki zapytań SQL](zad3_sql.png)

---

## Analiza teoretyczna: Porównanie formatów CSV i Parquet

W laboratorium wykorzystano dwa popularne formaty zapisu danych: CSV oraz Parquet. Różnią się one sposobem przechowywania danych i wydajnością pracy.

| Cecha | CSV | Parquet |
| :--- | :--- | :--- |
| **Sposób zapisu** | Dane zapisywane są wierszami. | Dane zapisywane są kolumnami. |
| **Typ pliku** | Plik tekstowy czytelny dla użytkownika. | Plik binarny wymagający odpowiednich narzędzi do odczytu. |
| **Typy danych** | Typy danych muszą być rozpoznawane podczas odczytu. | Schemat danych zapisany jest w pliku. |
| **Wydajność** | Wolniejszy przy dużych zbiorach danych. | Szybszy podczas analizy danych. |
| **Rozmiar plików** | Pliki zwykle zajmują więcej miejsca. | Lepsza kompresja i mniejszy rozmiar plików. |

### Wnioski

Format CSV jest prosty i wygodny do przechowywania mniejszych danych oraz wymiany plików między programami. Z kolei Parquet lepiej sprawdza się przy analizie dużych zbiorów danych w Apache Spark, ponieważ działa szybciej i zajmuje mniej miejsca na dysku.