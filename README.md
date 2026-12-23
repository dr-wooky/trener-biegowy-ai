# Trener biegowy AI — starter (`trener-biegowy-ai`)

Twój osobisty trener biegania jako repozytorium Markdown: agent AI pracujący
w tym folderze (np. Antigravity, OpenCode), a pliki Markdown są jego pamięcią
długotrwałą (profil, makrocykl,
dzienniczki, pomiary). Działa z zegarkiem przez MCP albo bez zegarka (ręcznie /
import plików).

## Jak to działa

Trzy warstwy plików:

1. **Reguły trenera — `AGENTS.md`** (główna instrukcja agenta): bramki przed
   pierwszym planem (medyczna, danych, stref/testów), zasady adaptacji planu,
   cotygodniowy cykl pracy i proaktywne aktualizowanie pamięci projektu.
2. **Onboarding — `START_HERE.md`**: pierwsze uruchomienie agent przeprowadza na
   czacie, po rozmowie sam zapisuje `profil.md` i tworzy
   szkielety plików z `szablony/`.
3. **Wiedza i pamięć — `referencje/` + katalogi robocze**: `metodyka.md` (dobre
   praktyki trenerskie), `telemetria.md` (jak pobierać dane z zegarka; agent
   rejestruje tu też własne narzędzia obliczeniowe, których używa zamiast
   liczyć „w głowie”) oraz istniejące od razu katalogi robocze `dzienniczki/`,
   `makrocykle/`, `pomiary/`, `taktyka/`, `narzedzia/` (agent wypełnia je przy starcie).

Przebieg: brak `profil.md` → onboarding → bramki → makrocykl i pierwszy tydzień
→ dalej cotygodniowy cykl: odczyt danych → ocena wykonania → plan kolejnego
tygodnia (zawsze z Mini-Info: faza i „tydzień X z Y”).

### Środowiska

- **OpenCode (pełny tryb):** subagent `telemetria`
  (`.opencode/agents/telemetria.md`) pobiera i normalizuje dane z MCP
  (treningi, sen, RHR, HRV, obciążenie) bez edycji plików; główny trener
  interpretuje dane i planuje.
- **Antigravity (i inne agenty, np. Claude Desktop, Cline):** ten sam zestaw
  plików i reguł; subagenta nie ma, więc główny agent pobiera dane sam,
  według `referencje/telemetria.md` (MCP, eksport `.fit`/`.tcx`/`.gpx`
  albo podsumowania wpisywane ręcznie).

### Przykład wdrożenia: konfiguracja z COROS przez MCP (stan na grudzień 2026)

Tak wygląda repo po kilku miesiącach pracy jednego z takich trenerów —
to tylko przykład jednej konfiguracji; starter działa też z innym zegarkiem
albo całkowicie ręcznie. Snapshot poniżej to oczyszczony rdzeń (bez plików
roboczych, zrzutów danych i kodu serwera MCP):

```
├── profil.md
├── .opencode/agents/telemetria.md
├── .agents/skills/coros-mcp/        ← lokalny serwer MCP COROS (osobny projekt)
├── dzienniczki/2026_07.md … 2026_12.md
├── makrocykle/jesien_2026_dycha.md, zima_2027_dycha.md, kalendarz_startow.md
├── pomiary/strefy_i_testy.md, historia_startow_enduhub.md/.csv
└── taktyka/odzywianie_i_sprzet.md, trening_w_domu_sprzet.md
```

Konfiguracja używa dwóch komplementarnych serwerów MCP: oficjalnego COROS
(bieżąca gotowość, poranne RHR, sen i HRV) oraz lokalnego `coros-mcp` z cache
SQLite (szczegóły treningów i lapów, wielotygodniowe trendy EvoLab). Subagent
`telemetria` pobiera z nich fakty i tabele; interpretacja i planowanie należą
do głównego trenera, a szczegóły źródeł i pułapek agent zapisuje w
`referencje/telemetria.md`.

## Szybki start

1. Otwórz ten folder w swoim agencie (OpenCode / Antigravity) i napisz:
   **„przeczytaj START_HERE.md i przeprowadź mnie przez pierwsze uruchomienie”**.
2. Agent przeprowadzi onboarding w zwykłej rozmowie na czacie: ton trenera, styl
   treningu, zegarek, liczbę dni, cele, wyniki, harmonogram, kontuzje i to, jak
   chcesz prowadzić pliki/dzienniczek, ustalacie po ludzku. Agent sam zapisuje
   wynik jako `profil.md` w tym folderze — niczego nie instalujesz ani nie uruchamiasz.
3. Agent zaproponuje podłączenie zegarka przez MCP (jeśli chcesz)
   i przygotuje pierwszy plan. Dalej: cotygodniowy cykl w `dzienniczki/`.

> Trener AI nie jest lekarzem i nie diagnozuje kontuzji. Sekrety/tokeny trzymaj
> w konfiguracji agenta, nigdy w plikach repo. Pliki robocze z Twoimi danymi
> (profil, dzienniczki, pomiary) to Twoja prywatna historia treningowa —
> decyduj sam, czy i co publikujesz dalej.
