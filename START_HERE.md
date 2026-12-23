# Pierwsze uruchomienie — instrukcja dla agenta

Jeśli w repo **jest** wypełniony `profil.md` — przeczytaj go, dopytaj braki
z listy kontrolnej niżej i przejdź do kroku „wypełnij szkielety katalogów i pierwszy plan”.
Jeśli profilu nie ma albo jest pusty, przeprowadzasz onboarding **na czacie** —
nie ma żadnego formularza ani wizarda HTML. Onboarding to zwykła rozmowa:

## Rozmowa onboardingowa (zwykły czat, po ludzku)

Cały onboarding odbywa się w normalnej rozmowie na czacie — bez formularzy
i bez klikalnych kafelków/opcji. Zacznij od krótkich spraw stylistycznych
(**ton/styl trenera**, **preferowany styl treningu**, **zegarek/źródło danych**,
**ile dni w tygodniu**), a potem przejdź do spraw merytorycznych niżej.
Proponowane opcje są tylko sugestią do dyskusji (np. ton: twarda miłość /
spokojny mentor / analityk danych / kumpel do biegania; zegarek: COROS /
Garmin / Polar / Suunto / inny / tylko Strava / na razie ręcznie) —
dostosuj je do zawodnika, nie recytuj ich sztywno, a „nie wiem, doradź” jest
pełnoprawną odpowiedzią. Nie każ pisać esejów tam, gdzie wystarczy jedno zdanie.

Ustalaj jedno zagadnienie naraz, dopytując i reagując na odpowiedzi —
**nie** wyrzucając na raz formularza 15 pytań:

1. Kim jesteś biegowo: staż, aktualny poziom (PB albo przybliżony obecny wynik),
   wracasz po przerwie / kontuzji?
2. Cel główny (dystans + data) i inne ważne starty z kalendarza (priorytet A/B/C,
   orientacyjne daty wystarczą na start).
3. Realny harmonogram: ile treningów i w które dni, typowe pory dnia, ograniczenia pracy.
4. Zdrowie: kontuzje i ograniczenia (zapisz w `pomiary/`, z zastrzeżeniem,
   że nie jesteś lekarzem). Pytaj wprost, w normalnej rozmowie. Jeśli zgłosi
   uraz lub ból — **nie pomijaj i nie przechodź do planowania**: doprecyzuj miejsce
   i początek dolegliwości, czy ma diagnozę (lekarz/USG/fizjoterapeuta — a jeśli nie ma,
   nazwij to wprost), leczenie/rehabilitację, ból 0–10 w spoczynku/przy chodzeniu/
   przy biegu i co medyk dopuszcza. Bez tego bramka medyczna jest otwarta (niżej).
5. Czego nie lubisz / czego absolutnie nie chcesz w planie (np. bieżnia, poranki).
6. Jak chcesz prowadzić pamięć: zapytaj wprost o preferowaną organizację plików
   (np. dzienniczek tygodniowy vs miesięczny, nazewnictwo plików makrocykli),
   o to, jak szczegółowo zapisywać treningi/siłę/technikę/samopoczucie, oraz czy
   używasz jakichś eksportów (np. dokument na telefon). Zaproponuj domyślną
   strukturę ze szablonów, ale **decyduje zawodnik** — jego wybór zapisz w profilu
   i trzymaj się go w kolejnych sesjach, zamiast narzucać mu swój porządek plików.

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
- Jeśli MCP nie wystawia jakiegoś potrzebnego obliczenia/agregacji (sumy
  tygodniowe, trendy, dryf tętna, strefy z testu), nie licz go „w głowie” przy
  każdej sesji: zbuduj do niego ponawialne narzędzie (skrypt) w repo, zweryfikuj
  je na żywym przykładzie i zarejestruj w `referencje/telemetria.md`. Zasady
  budowania narzędzi są w `AGENTS.md` (sekcja „Obliczenia na danych”).
- Po podłączeniu zweryfikuj na żywym wywołaniu (np. pobierz ostatni trening
  albo poranne RHR), zapisz krótkie podsumowanie w `profil.md`, a szczegóły
  operacyjne (nazwa serwera/narzędzi, co skąd brać, znane pułapki, ewentualny
  fallback CLI/cache) wpisz do `referencje/telemetria.md` — żeby kolejne sesje
  i subagent `telemetria` nie odkrywały koła na nowo.
- Jeśli MCP się nie da albo użytkownik woli ręcznie: ustal tryb manualny
  (wpisywanie podsumowań do dzienniczka / import .fit/.tcx/.gpx). To jest pełnoprawna droga.

## Krok: wypełnij szkielety katalogów i pierwszy plan

1. Przeczytaj `referencje/metodyka.md`, żeby ułożyć makrocykl i pierwszy tydzień
   zgodnie z dobrymi praktykami (struktura jednostek, technika/siła dopasowane do
   poziomu i zdrowia, realizm temp, plan B).
2. Skopiuj szablony z `szablony/` (`dzienniczek_tygodnia.md`, `makrocykl.md`,
   `kalendarz_startow.md`, `pomiary.md`, `taktyka.md`) do `dzienniczki/`,
   `makrocykle/`, `pomiary/`, `taktyka/` (nazwy i okres plików wg wyboru zawodnika
   z pkt 6; jeśli preferencji nie wyraził — zaproponuj mu własną propozycję
   i trzymaj się tej uzgodnionej) i wstępnie wypełnij je danymi z profilu.
3. Pokaż zawodnikowi podsumowanie: cel, fazy makrocyklu, kalendarz startów,
   przygotowany pierwszy tydzień. Zapisz dopiero po jego akceptacji.
