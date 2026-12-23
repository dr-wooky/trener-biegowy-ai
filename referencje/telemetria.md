# Telemetria i MCP — mapa źródeł i zasady pobierania

Ten plik jest **operacyjną ściągawką** dla głównego trenera i subagenta `telemetria`.
Gdy skonfigurujesz połączenie z zegarkiem/platformą (MCP, eksport lub tryb ręczny),
wypełnij dolną sekcję — dzięki temu kolejne sesje nie będą „odkrywać koła na nowo”.

> Nigdy nie zapisuj tu tokenów, haseł, kluczy API ani danych logowania.
> Sekrety trzymaj wyłącznie w konfiguracji klienta/środowiska (objętej `.gitignore`).

## Ogólne zasady higieny danych (zawsze aktywne)

- **Bez surowych strumieni sekundowych:** nie ładuj plików FIT ani serii 1-sekundowych bez wyraźnej prośby zawodnika — pobieraj podsumowania, kluczowe okrążenia/sekcje robocze i dzienne agregaty.
- **Zakres dat i strefa czasowa:** jawnie sprawdzaj datę początkową/końcową (i pamiętaj, że wiele platform zapisuje nocny sen pod datą wybudzenia).
- **Braki i rozbieżności nazywaj wprost:** brak danych ≠ zero; jeśli dwa źródła podają różne wartości, wskaż oba i źródło uznane za miarodajne.
- **Wgrywanie treningów do zegarka:** `dzienniczki/` jest nadrzędnym kalendarzem. Nie wgrywaj automatycznie prostych biegów ani siły; złożone interwały wgrywaj wyłącznie na wyraźne życzenie zawodnika (i jeśli MCP to obsługuje).

## Skonfigurowane źródła (uzupełnić po podłączeniu)

- **Status:** brak / skonfigurowane / tryb ręczny *(aktualizacja: …)*
- **Decyzja o braku/odroczeniu MCP (jeśli dotyczy):** data decyzji i data powrotu do tematu w `profil.md`.

| Nazwa serwera / narzędzia MCP | Typ (lokalny/zdalny/eksport) | Do czego służy (specjalizacja) | Zweryfikowane na żywo (data) |
|---|---|---|---|
| *(np. serwer producenta / Strava / import .fit)* |  |  |  |

## Co skąd brać (źródło rozstrzygające dla kluczowych metryk)

- **Aktywności i okrążenia (lapy):** …
- **Poranne RHR:** …
- **HRV i sen:** …
- **Obciążenie / gotowość / tempo progowe / VO2max:** …
- **Biomechanika / czujnik (kadencja, GCT, asymetria — jeśli dostępne):** …

## Znane pułapki i ograniczenia

*(Dopisz każdą napotkaną pułapkę z datą — np. zawyżane pole RHR w jednym z narzędzi, zaokrąglane wartości, wyzerowane dystanse w lapach, rozładowany pas HR, data snu.)*

- Brak zapisanych pułapek.

## Narzędzia lokalne budowane przez agenta

Pierwsze źródło agregacji to MCP/platforma zegarka. Jeśli MCP nie wystawia
potrzebnego obliczenia (np. sumy tygodniowe, dryf tętna/decoupling, trendy,
strefy z testu), agent **buduje ponawialne narzędzie (skrypt) w repo** zamiast
liczyć to „w głowie” przy każdej sesji. Katalog narzędzi i jego organizację
ustal z zawodnikiem tak jak organizację plików (domyślnie zaproponuj `narzedzia/`).
Narzędzie ma przyjmować dane wejściowe jako argumenty (zakres dat, ID aktywności —
nic zaszytego na sztywno), nie zawierać sekretów, być zweryfikowane na żywym
przykładzie i wpisane poniżej, żeby kolejne sesje je reuse’owały zamiast
tworzyć jednorazowe skrypty. Subagent `telemetria` nie buduje plików (ma zakaz
edycji) — on tylko zgłasza brakującą agregację jako lukę danych.

| Narzędzie (ścieżka) | Do czego służy | Źródło danych | Jak uruchomić | Zweryfikowane na żywo (data) |
|---|---|---|---|---|
| *(brak — uzupełnia agent po zbudowaniu pierwszego narzędzia)* |  |  |  |  |

## Fallback (gdy MCP nie jest dostępne w bieżącej sesji)

- **Synchronizacja / lokalny cache / CLI (jeśli istnieje):** …
- **Droga ręczna:** import plików `.fit` / `.tcx` / `.gpx` lub krótkie podsumowanie zawodnika w `dzienniczki/`.
