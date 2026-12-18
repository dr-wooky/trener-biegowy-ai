# Pierwsze uruchomienie — instrukcja dla agenta

Jeśli w repo **jest** wypełniony `profil.md` (albo `profil.json`) — przeczytaj go,
dopytaj braki z listy kontrolnej niżej i przejdź do kroku 4. Jeśli profilu nie ma
albo jest pusty, zaproponuj użytkownikowi **jedną z trzech dróg** — ale kolejność
ma znaczenie: **domyślnie rekomenduj drogę 1 (wizard na lokalnym serwerze)**.
Droga 2 to wariant, gdy użytkownik nie chce uruchamiać pliku wykonywalnego.
Droga 3 (wywiad w czacie) jest **wyłącznie fallbackiem** — proponuj ją dopiero,
gdy użytkownik odrzuci obie formy wizarda albo gdy żaden wizard nie działa
w jego środowisku. **Nie rekomenduj czatu jako domyślnej/opcji nr 1** i nie
stawiaj go na pierwszym miejscu listy wyboru tylko dlatego, że jest najprostszy
dla Ciebie. Jeśli sam nie możesz uruchomić serwera za użytkownika (brak uprawnień,
brak GUI) — podaj mu dokładną komendę/ścieżkę do kliknięcia i poczekaj na „gotowe”;
to nie powód, by obniżać rekomendację wizarda:

## Droga 1 — lokalny serwer wizarda (najwygodniejsza, zapisuje sam)

Powiedz użytkownikowi (krótko, własnymi słowami), np.:

> „Mam tu małą stronkę-wywiad. Działa tylko na Twoim komputerze — nic nie wysyła
> do internetu — a na końcu sama zapisze wynik jako `profil.md` tutaj, w tym folderze.
> Uruchom: `wizard/uruchom.bat` (Windows) albo `wizard/uruchom.sh` (macOS/Linux),
> albo ręcznie: `python wizard/serwer.py`. Otworzy się przeglądarka, poklikasz
> parę kroków, klikniesz „Zapisz i wróć do agenta” i napiszesz mi tu: gotowe.”

Po jego „gotowe” przeczytaj `profil.md` z katalogu głównego repo.

Wykrywanie systemu: zapytaj użytkownika albo sprawdź środowisko narzędziowe —
Windows → `.bat`/`py`, macOS/Linux → `.sh`/`python3`. Serwer startuje tylko na
`127.0.0.1` z losowym tokenem w adresie; to normalne i bezpieczne, wytłumacz to,
jeśli zapyta. Jeśli Python jest niedostępny — droga 2.

## Droga 2 — statyczny HTML bez serwera (nic nie instalujesz, nic nie uruchamiasz)

> „Nie chcesz uruchamiać żadnych plików? Otwórz po prostu `wizard/index.html`
> w przeglądarce (podwójne kliknięcie), wypełnij kroki i kliknij
> „Pobierz profil.md”. Zapisz pobrany plik do tego folderu repo i napisz: gotowe.”

Przeczytaj pobrany `profil.md`. (W Chrome/Edge strona sama zaproponuje zapis
do wybranego folderu; w innych przeglądarkach plik ląduje w `Pobrane`.)

## Droga 3 — wywiad w czacie (tylko fallback: zero plików tymczasowych)

> „Wolisz pogadać? Zadaję te same pytania tutaj, krok po kroku, możesz odpowiadać
> jednym zdaniem naraz.”

Zadaj pytania z wizarda w rozmowie i **zapisz wynik sam** do `profil.md`.

## Lista kontrolna — dopytaj to, czego brakuje w profilu

1. Imię/pseudonim i jak zwracać się do zawodnika; wybrany ton trenera.
2. Cel główny (dystans + data) i inne ważne starty z kalendarza (priorytet A/B/C,
   orientacyjne daty wystarczą na start).
3. Rekordy życiowe (albo przybliżony aktualny poziom) i staż biegowy.
4. Ile treningów w tygodniu realnie jest możliwe i w które dni; typowy harmonogram.
5. Zegarek / ekosystem danych (np. COROS, Garmin, Polar, Suunto, tylko Strava,
   albo „na razie ręcznie”) oraz system operacyjny komputera.
6. Kontuzje i ograniczenia zdrowotne (zapisz w `pomiary/`, z zastrzeżeniem,
   że nie jesteś lekarzem).
7. Preferowana metoda treningowa — jeśli zawodnik nie wie, zaproponuj 2–3 sensowne
   opcje dopasowane do celu i stażu; nie narzucaj jednej „jedynej słusznej”.

## Krok: dane z zegarka (MCP) — zaproponuj, nie wymuszaj

Zapytaj, czy chce podłączyć zegarek. Jeśli tak:
- Sam sprawdź **aktualne** możliwości dla jego marki (narzędzia webowe/dokumentacja
  producenta i społeczności) — nie korzystaj ze starej wiedzy jako pewnika.
- Poprowadź konfigurację jego klienta (OpenCode, Claude Desktop, Cline,
  Antigravity itd.) krok po kroku, **z jego zgodą na każdą zmianę konfiguracji**.
- Po podłączeniu zweryfikuj na żywym wywołaniu (np. pobierz ostatni trening
  albo poranne RHR) i zapisz w `profil.md`, co działa.
- Jeśli MCP się nie da albo użytkownik woli ręcznie: ustal tryb manualny
  (wpisywanie podsumowań do dzienniczka / import .fit/.tcx/.gpx). To jest pełnoprawna droga.

## Krok: utwórz szkielety i pierwszy plan

1. Skopiuj szablony z `szablony/` do `dzienniczki/`, `makrocykle/`, `pomiary/`, `taktyka/`
   (nazwy plików wg bieżącego miesiąca / celu) i wstępnie wypełnij je danymi z profilu.
2. Pokaż zawodnikowi podsumowanie: cel, fazy makrocyklu, kalendarz startów,
   przygotowany pierwszy tydzień. Zapisz dopiero po jego akceptacji.
3. Dopisz do `profil.md` datę pierwszego uruchomienia i wybraną drogę (1/2/3),
   żeby kolejne sesje nie zaczynały onboarding od nowa.
