# Pierwsze uruchomienie — instrukcja dla agenta

Jeśli w repo **jest** wypełniony `profil.md` — przeczytaj go, dopytaj braki
z listy kontrolnej niżej i przejdź do kroku „utwórz szkielety i pierwszy plan”.
Jeśli profilu nie ma albo jest pusty, przeprowadzasz onboarding **na czacie** —
nie ma żadnego formularza ani wizarda HTML. Dwie warstwy rozmowy:

## Warstwa 1 — szybkie wybory (klikane, nie pisane)

Ustal rzeczy, które da się wybrać z gotowych opcji: **ton/styl trenera**,
**preferowany styl treningu**, **zegarek/źródło danych**, **ile dni w tygodniu**.
Jeśli środowisko wspiera pytania wyboru z kafelkami (np. OpenCode — narzędzie
typu question) — użyj ich, po jednym pytaniu naraz, z własną odpowiedzią zawsze
dostępną. Jeśli nie wspiera — wypisz krótko numerowane opcje i poproś o numer
albo własną odpowiedź. Nie każ pisać esejów tam, gdzie wystarczy kliknięcie.

Przykładowe opcje (dostosuj do zawodnika, nie recytuj sztywno):
- Ton: twarda miłość / spokojny mentor / analityk danych / kumpel do biegania.
- Styl treningu: „nie wiem, doradź” jest pełnoprawną odpowiedzią we wszystkich
  pytaniach stylistycznych; w razie potrzeby zaproponuj 2–3 sensowne opcje
  dopasowane do celu i stażu, nie narzucaj jednej „jedynej słusznej”.
- Zegarek: COROS / Garmin / Polar / Suunto / inny / tylko Strava / na razie ręcznie.

## Warstwa 2 — rozmowa merytoryczna (pytania otwarte, po ludzku)

Resztę ustalasz w normalnej rozmowie, jedno zagadnienie naraz, dopytując
i reagując na odpowiedzi — **nie** wyrzucając na raz formularza 15 pytań:

1. Kim jesteś biegowo: staż, aktualny poziom (PB albo przybliżony obecny wynik),
   wracasz po przerwie / kontuzji?
2. Cel główny (dystans + data) i inne ważne starty z kalendarza (priorytet A/B/C,
   orientacyjne daty wystarczą na start).
3. Realny harmonogram: ile treningów i w które dni, typowe pory dnia, ograniczenia pracy.
4. Zdrowie: kontuzje i ograniczenia (zapisz w `pomiary/`, z zastrzeżeniem,
   że nie jesteś lekarzem). Pytaj wprost, to jest za ważne na kafelki.
5. Czego nie lubisz / czego absolutnie nie chcesz w planie (np. bieżnia, poranki).

## Po rozmowie — Ty zapisujesz profil

1. Zapisz wynik do `profil.md` w katalogu głównym repo własnymi słowami agenta
   (nie wymagaj od użytkownika żadnego pliku z zewnątrz). Struktura profilu:
   zawodnik (imię, status), cel i kalendarz, punkt wyjścia (PB/staż/dni/kontuzje),
   sprzęt i źródło danych, ton, metoda, preferencje, uwagi. Datę pierwszego
   uruchomienia dopisz na końcu.
2. Pokaż użytkownikowi krótkie podsumowanie profilu i zapytaj, czy coś poprawić.
3. Dalej: krok MCP (niżej) i szkielety + pierwszy plan.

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
