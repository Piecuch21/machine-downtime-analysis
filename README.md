# Machine Downtime Analysis

Analiza przestojów maszyn, jakości danych operacyjnych oraz głównych przyczyn awarii z wykorzystaniem **Pythona (`pandas`, `matplotlib`)** i **SQL (`SQLite`)**.

## Problem i cel projektu
W danych z linii produkcyjnych i stanowisk zautomatyzowanych często pojawiają się duplikaty, błędy formatu dat, ujemne lub nielogiczne czasy przestojów oraz brakujące kody przyczyn. Projekt pokazuje kompletny potok analityczny:
1. **Audyt i czyszczenie danych (`src/clean_data.py`)** – standaryzacja identyfikatorów, usuwanie duplikatów, filtrowanie niepoprawnych rekordów oraz jawne oznaczanie brakujących kodów jako `UNCLASSIFIED`.
2. **Modelowanie i zapytania SQL (`sql/schema.sql`, `sql/queries.sql`, `src/load_and_analyze_sql.py`)** – załadowanie oczyszczonych danych do bazy SQLite, powiązanie ze słownikiem przyczyn (`JOIN`) oraz wyliczenie udziałów procentowych i rozkładu na zmiany.
3. **Wizualizacja wyników (`src/plot_summary.py`)** – wygenerowanie czytelnego wykresu łącznego czasu przestojów wg przyczyny.

## Wizualizacja
![Total Machine Downtime by Reason Code](reports/figures/downtime_by_reason.png)

## Struktura projektu
- `data/raw/` – surowe dane wejściowe (`downtime_logs.csv`)
- `data/processed/` – dane po czyszczeniu (`downtime_clean.csv`) oraz lokalna baza SQLite (`downtime.db`)
- `sql/` – schemat bazy (`schema.sql`) oraz zapytania analityczne (`queries.sql`)
- `src/` – skrypty generowania danych, czyszczenia, ładowania do SQL i tworzenia wykresów
- `reports/figures/` – wygenerowane wykresy

## Jak uruchomić lokalnie
```bash
pip install -r requirements.txt
python src/generate_raw_data.py
python src/clean_data.py
python src/load_and_analyze_sql.py
python src/plot_summary.py

@'
# Machine Downtime Analysis

Analiza przestojów maszyn, jakości danych operacyjnych oraz głównych przyczyn awarii z wykorzystaniem **Pythona (`pandas`, `matplotlib`)** i **SQL (`SQLite`)**.

## Problem i cel projektu
W danych z linii produkcyjnych i stanowisk zautomatyzowanych często pojawiają się duplikaty, błędy formatu dat, ujemne lub nielogiczne czasy przestojów oraz brakujące kody przyczyn. Projekt pokazuje kompletny potok analityczny:
1. **Audyt i czyszczenie danych (`src/clean_data.py`)** – standaryzacja identyfikatorów, usuwanie duplikatów, filtrowanie niepoprawnych rekordów oraz jawne oznaczanie brakujących kodów jako `UNCLASSIFIED`.
2. **Modelowanie i zapytania SQL (`sql/schema.sql`, `sql/queries.sql`, `src/load_and_analyze_sql.py`)** – załadowanie oczyszczonych danych do bazy SQLite, powiązanie ze słownikiem przyczyn (`JOIN`) oraz wyliczenie udziałów procentowych i rozkładu na zmiany.
3. **Wizualizacja wyników (`src/plot_summary.py`)** – wygenerowanie czytelnego wykresu łącznego czasu przestojów wg przyczyny.

## Wizualizacja
![Total Machine Downtime by Reason Code](reports/figures/downtime_by_reason.png)

## Struktura projektu
- `data/raw/` – surowe dane wejściowe (`downtime_logs.csv`)
- `data/processed/` – dane po czyszczeniu (`downtime_clean.csv`) oraz lokalna baza SQLite (`downtime.db`)
- `sql/` – schemat bazy (`schema.sql`) oraz zapytania analityczne (`queries.sql`)
- `src/` – skrypty generowania danych, czyszczenia, ładowania do SQL i tworzenia wykresów
- `reports/figures/` – wygenerowane wykresy

## Jak uruchomić lokalnie
```bash
pip install -r requirements.txt
python src/generate_raw_data.py
python src/clean_data.py
python src/load_and_analyze_sql.py
python src/plot_summary.py
@'
# Machine Downtime Analysis

Analiza przestojów maszyn, jakości danych operacyjnych oraz głównych przyczyn awarii z wykorzystaniem **Pythona (`pandas`, `matplotlib`)** i **SQL (`SQLite`)**.

## Problem i cel projektu
W danych z linii produkcyjnych i stanowisk zautomatyzowanych często pojawiają się duplikaty, błędy formatu dat, ujemne lub nielogiczne czasy przestojów oraz brakujące kody przyczyn. Projekt pokazuje kompletny potok analityczny:
1. **Audyt i czyszczenie danych (`src/clean_data.py`)** – standaryzacja identyfikatorów, usuwanie duplikatów, filtrowanie niepoprawnych rekordów oraz jawne oznaczanie brakujących kodów jako `UNCLASSIFIED`.
2. **Modelowanie i zapytania SQL (`sql/schema.sql`, `sql/queries.sql`, `src/load_and_analyze_sql.py`)** – załadowanie oczyszczonych danych do bazy SQLite, powiązanie ze słownikiem przyczyn (`JOIN`) oraz wyliczenie udziałów procentowych i rozkładu na zmiany.
3. **Wizualizacja wyników (`src/plot_summary.py`)** – wygenerowanie czytelnego wykresu łącznego czasu przestojów wg przyczyny.

## Wizualizacja
![Total Machine Downtime by Reason Code](reports/figures/downtime_by_reason.png)

## Struktura projektu
- `data/raw/` – surowe dane wejściowe (`downtime_logs.csv`)
- `data/processed/` – dane po czyszczeniu (`downtime_clean.csv`) oraz lokalna baza SQLite (`downtime.db`)
- `sql/` – schemat bazy (`schema.sql`) oraz zapytania analityczne (`queries.sql`)
- `src/` – skrypty generowania danych, czyszczenia, ładowania do SQL i tworzenia wykresów
- `reports/figures/` – wygenerowane wykresy

## Jak uruchomić lokalnie
```bash
pip install -r requirements.txt
python src/generate_raw_data.py
python src/clean_data.py
python src/load_and_analyze_sql.py
python src/plot_summary.py
