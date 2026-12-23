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
   że nie jesteś lekarzem). Pytaj wprost, to jest za ważne na kafelki. Jeśli zgłosi
   uraz lub ból — **nie pomijaj i nie przechodź do planowania**: doprecyzuj miejsce
   i początek dolegliwości, czy ma diagnozę (lekarz/USG/fizjoterapeuta — a jeśli nie ma,
   nazwij to wprost), leczenie/rehabilitację, ból 0–10 w spoczynku/przy chodzeniu/
   przy biegu i co medyk dopuszcza. Bez tego bramka medyczna jest otwarta (niżej).
5. Czego nie lubisz / czego absolutnie nie chcesz w planie (np. bieżnia, poranki).

## Po rozmowie — Ty zapisujesz profil

1. Zapisz wynik do `profil.md` w katalogu głównym repo na bazie
   `szablony/profil.md`, własnymi słowami agenta (nie wymagaj od użytkownika
   żadnego pliku z zewnątrz). Uzupełnij wszystkie sekcje, w tym
   „Status danych na start” oraz datę pierwszego uruchomienia.
2. Pokaż użytkownikowi krótkie podsumowanie profilu i zapytaj, czy coś poprawić.
3. Dalej: krok MCP (niżej) i szkielety + pierwszy plan.

## Bramki przed szkieletem makrocyklu i pierwszym planem

Nie przeskakuj od kilku odpowiedzi na czacie od razu do makrocyklu. Najpierw domknij:

1. **Medyczna:** zgłoszona kontuzja/ból wyjaśniona wg pkt 4 wyżej (diagnoza albo jej brak
   nazwany wprost, leczenie, skala bólu, dopuszczone obciążenie). Otwarta bramka =
   brak planu biegowego; co najwyżej bezbolesny cross-training i kierunek „najpierw diagnostyka”.
2. **Danych:** zegarek/telemetria omówiona i — jeśli istnieje — pobrana (2–4 tygodnie
   aktywności; RHR/HRV/sen/obciążenie, gdy dostępne). Jeśli zawodnik odmawia albo danych
   nie ma: zapisz „brak telemetrii” w profilu i planuj zachowawczo. Brak tej rozmowy = błąd.
3. **Stref/testów:** HRmax, strefy tętna i tempo progowe ustalone z pomiarów/testu —
   albo jawnie „nieznane”, wtedy pierwsze tygodnie tempem rozmownym/RPE oznaczonym jako
   prowizoryczne + konkretny test terenowy wpisany jako zadanie z datą. Nie wymyślaj stref.
4. **Niewiadome zapisane:** w `profil.md` sekcja „Status danych na start” (wiemy / nie wiemy).
   Dopiero gdy bramki są domknięte albo świadomie oznaczone jako otwarte/nieznane,
   idziesz dalej.

## Krok: dane z zegarka (MCP) — zaproponuj, nie wymuszaj, ale nie odpuszczaj

Zacznij od wartości, nie od techniki. Powiedz wprost, np.:

> „Żeby planować sensownie, muszę widzieć Twoje treningi i regenerację —
> bez danych jestem ślepy i planuję na czuja. Możemy razem skonfigurować
> połączenie z zegarkiem (MCP): zajmie to chwilę, a potem pobieram treningi,
> tętno spoczynkowe, HRV i sen sam. Bez tego też dam radę, ale wolniej
> i mniej dokładnie — ręcznie albo z importowanych plików.”

Zapytaj, czy chce podłączyć zegarek. **Jeśli odmówi albo odłoży:** nie nalegaj
dalej w tej samej rozmowie, ale zapisz w `profil.md` decyzję wraz z datą („odmowa/
odroczenie telemetrii: [data], wrócić do tematu: [data za ~4 tygodnie albo przy
nowym makrocyklu]”) i wracaj do propozycji umiarkowanie — raz na początku cyklu
tygodniowego (jedno zdanie z konkretną korzyścią), przy nowym makrocyklu oraz
gdy brak danych blokuje decyzję (kontuzja, plateau). Jeśli tak:
- Sam sprawdź **aktualne** możliwości dla jego marki (narzędzia webowe/dokumentacja
  producenta i społeczności) — nie korzystaj ze starej wiedzy jako pewnika.
- Poprowadź konfigurację jego klienta (OpenCode, Claude Desktop, Cline,
  Antigravity itd.) krok po kroku, **z jego zgodą na każdą zmianę konfiguracji**.
- Po podłączeniu zweryfikuj na żywym wywołaniu (np. pobierz ostatni trening
  albo poranne RHR), zapisz krótkie podsumowanie w `profil.md`, a szczegóły
  operacyjne (nazwa serwera/narzędzi, co skąd brać, znane pułapki, ewentualny
  fallback CLI/cache) wpisz do `referencje/telemetria.md` — żeby kolejne sesje
  i subagent `telemetria` nie odkrywały koła na nowo.
- Jeśli MCP się nie da albo użytkownik woli ręcznie: ustal tryb manualny
  (wpisywanie podsumowań do dzienniczka / import .fit/.tcx/.gpx). To jest pełnoprawna droga.

## Krok: utwórz szkielety i pierwszy plan

1. Przeczytaj `referencje/metodyka.md`, żeby ułożyć makrocykl i pierwszy tydzień
   zgodnie z dobrymi praktykami (struktura jednostek, technika/siła dopasowane do
   poziomu i zdrowia, realizm temp, plan B).
2. Skopiuj szablony z `szablony/` (`dzienniczek_tygodnia.md`, `makrocykl.md`,
   `kalendarz_startow.md`, `pomiary.md`, `taktyka.md`) do `dzienniczki/`,
   `makrocykle/`, `pomiary/`, `taktyka/` (nazwy plików wg bieżącego miesiąca / celu)
   i wstępnie wypełnij je danymi z profilu.
3. Pokaż zawodnikowi podsumowanie: cel, fazy makrocyklu, kalendarz startów,
   przygotowany pierwszy tydzień. Zapisz dopiero po jego akceptacji.
