# Laboratorium 3 – Strukturyzacja kodu i CI

Projekt dzieli pipeline klasyfikacyjny na niezależne moduły:
- `data_prep.py` – wczytywanie i podział danych,
- `train.py` – trenowanie i zapis modelu,
- `evaluate.py` – ewaluacja zapisanego modelu,
- `.env` – lokalna konfiguracja (nie jest commitowany),
- `.env.example` – szablon wymaganych zmiennych,
- `tests/` – testy jednostkowe pytest.

## Uruchomienie w VS Code

W terminalu, w katalogu projektu:

```bash
python -m pip install -r requirements.txt
```

1. Uruchom trening:
```bash
python train.py
```

2. Uruchom ewaluację:
```bash
python evaluate.py
```

3. Uruchom testy:
```bash
python -m pytest -v
```

Wyniki ewaluacji zostaną zapisane w `wyniki.txt`, a model w `models/model.joblib`.
Dane `data/wine.csv` pochodzą z wbudowanego zbioru Wine biblioteki scikit-learn,
wykorzystanego również w poprzednim laboratorium.

## Uwaga dotycząca repozytorium

Plik `.env` zawiera lokalne wartości konfiguracyjne i jest wykluczony przez `.gitignore`.
Do repozytorium należy dodać `.env.example`, a nie `.env`.
