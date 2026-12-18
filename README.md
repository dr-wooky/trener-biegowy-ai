# Trener biegowy — starter

Twój osobisty trener AI w repozytorium Markdown. Działa z dowolnym agentem
(OpenCode, Claude Desktop, Cline, Antigravity…), z zegarkiem albo bez.

## Szybki start

1. Otwórz ten folder w swoim agencie i napisz: **„przeczytaj START_HERE.md i przeprowadź mnie przez pierwsze uruchomienie”**.
2. Agent zaproponuje jedną z trzech dróg:

| Droga | Co robisz | Wynik |
|---|---|---|
| **1. Serwer wizarda** (Windows: `wizard/uruchom.bat`, macOS/Linux: `wizard/uruchom.sh`, albo `python wizard/serwer.py`) | Wypełniasz formularz w przeglądarce; działa tylko lokalnie, nic nie wysyła do internetu | Serwer sam zapisuje `profil.md` do tego folderu |
| **2. Statyczny HTML** | Otwierasz `wizard/index.html` podwójnym kliknięciem (bez uruchamiania czegokolwiek) | Pobierasz `profil.md` i wrzucasz go do tego folderu |
| **3. Wywiad w czacie** | Odpowiadasz agentowi na te same pytania | Agent zapisuje `profil.md` za Ciebie |

3. Agent dopyta braki, zaproponuje podłączenie zegarka przez MCP (jeśli chcesz)
   i przygotuje pierwszy plan. Dalej: cotygodniowy cykl w `dzienniczki/`.

> Trener AI nie jest lekarzem i nie diagnozuje kontuzji. Sekrety/tokeny trzymaj
> w konfiguracji agenta, nigdy w plikach repo.
