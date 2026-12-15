# SI_projekt: The After-Work Drink Advisor

System doradczy oparty na regułowej bazie wiedzy (CLIPS) z generycznym interfejsem graficznym w języku Python. Aplikacja dobiera odpowiedni napój na spotkanie po pracy na podstawie kontekstowego dialogu z użytkownikiem, odwzorowującego diagram decyzyjny *The After-Work Drink Chart* (Bloomberg Businessweek).

## Autorzy

* Adam Woziński (164119)
* Bogdan Woźniak (164122)

## Środowisko i wersje bibliotek

Pełna lista zależności znajduje się w pliku `requirements.txt`.

* **Python:** 3.9+
* **clipspy:** `>= 1.0.5` — silnik wnioskowania CLIPS
* **PyQt6:** `>= 6.7.0` — interfejs graficzny (GUI)
* **pytest:** `>= 8.0.0` — testy automatyczne bazy wiedzy i spójności zasobów
* **pyinstaller:** `>= 6.10.0` — budowanie pliku wykonywalnego

## Architektura i struktura projektu

Projekt zachowuje pełną separację warstwy interfejsu, mechanizmu wnioskowania, bazy wiedzy oraz zasobów zewnętrznych:

```text
.
├── main.py                    # Punkt startowy aplikacji
├── requirements.txt           # Zależności Pythona
├── app/
│   ├── engine.py              # Generyczny most Python <-> CLIPS (clipspy)
│   ├── resource_loader.py     # Ładowanie plików językowych i grafik z JSON
│   └── gui.py                 # Generyczny interfejs użytkownika (PyQt6)
├── kb/
│   ├── templates.clp          # Szablony faktów (answer, ui-state)
│   ├── rules_start.clp        # Reguła pytania początkowego
│   ├── rules_boss.clp         # Reguły gałęzi: Your boss
│   ├── rules_colleague.clp    # Reguły gałęzi: A colleague
│   ├── rules_group.clp        # Reguły gałęzi: A group
│   └── rules_client.clp       # Reguły gałęzi: A client or business contact
├── resources/
│   ├── lang_en.json           # Treści pytań, odpowiedzi i opisów (EN)
│   ├── lang_pl.json           # Treści pytań, odpowiedzi i opisów (PL)
│   └── images/                # Grafiki dla rekomendacji oraz stanów STOP
└── tests/
    └── test_engine.py         # Automatyczna weryfikacja wszystkich ścieżek decyzyjnych