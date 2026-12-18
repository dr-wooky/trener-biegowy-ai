#!/usr/bin/env python3
"""Lokalny serwer wizarda trenera biegowego (tylko stdlib Pythona).

Uruchomienie:  python serwer.py [--port 8765] [--no-browser]
Serwer nasłuchuje wyłącznie na 127.0.0.1, wymaga losowego tokenu w adresie URL
i zapisuje wynik formularza do katalogu głównego repo (profil.md + profil.json).
"""
import argparse
import json
import secrets
import sys
import webbrowser
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

WIZARD_DIR = Path(__file__).resolve().parent
REPO_DIR = WIZARD_DIR.parent
TOKEN = secrets.token_urlsafe(24)
MAX_BODY = 64 * 1024


def render_md(d: dict) -> str:
    def g(key, fallback="—"):
        v = str(d.get(key, "")).strip()
        return v or fallback

    return f"""# Profil zawodnika

Utworzono przez wizard: {d.get('_saved_at', '')}
Droga uruchomienia: lokalny serwer wizarda (wizard/serwer.py)

## Zawodnik
- Imię / pseudonim: {g('imie')}
- Status: {g('status')}
- Sposób zwracania się: {g('zwrot')}
- Ton trenera: {g('ton')}
- System operacyjny: {g('system')}

## Cel i kalendarz
- Cel główny: {g('cel_glowny')}
- Data celu: {g('data_celu')}
- Inne ważne starty: {g('starty_inne')}

## Punkt wyjścia
- Rekordy / aktualny poziom: {g('pb')}
- Staż biegowy: {g('staz')}
- Dni treningowe w tygodniu: {g('dni')}
- Kontuzje / ograniczenia: {g('kontuzje')}

## Sprzęt i metoda
- Zegarek / źródło danych: {g('zegarek')}
- Preferowana metoda treningu: {g('metoda')}
- Preferencje treningowe: {g('preferencje')}
- Uwagi od zawodnika: {g('uwagi')}
"""


class Handler(BaseHTTPRequestHandler):
    server_version = "WizardTrenera/1.0"

    def log_message(self, fmt, *args):  # ciszej w konsoli
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body: bytes, ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path not in ("/", "/index.html"):
            self._send(404, b"Nie znaleziono")
            return
        qs = parse_qs(parsed.query)
        if qs.get("t", [""])[0] != TOKEN:
            self._send(403, "Brak poprawnego tokenu. Uruchom wizard przez uruchom.bat / uruchom.sh albo: python serwer.py".encode())
            return
        page = (WIZARD_DIR / "index.html").read_bytes()
        self._send(200, page, "text/html; charset=utf-8")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/zapisz":
            self._send(404, b"Nie znaleziono")
            return
        qs = parse_qs(parsed.query)
        if qs.get("t", [""])[0] != TOKEN:
            self._send(403, b"Brak poprawnego tokenu")
            return
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > MAX_BODY:
            self._send(413, "Nieprawidłowy rozmiar danych".encode())
            return
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self._send(400, "Nieprawidłowe dane JSON".encode())
            return
        if not isinstance(data, dict):
            self._send(400, b"Oczekiwano obiektu JSON")
            return
        # Tylko znane, tekstowe pola — żadnych sekretów w profilu.
        keys = ["imie", "zwrot", "status", "ton", "system", "cel_glowny", "data_celu",
                "starty_inne", "pb", "staz", "dni", "kontuzje", "zegarek",
                "metoda", "preferencje", "uwagi"]
        clean = {k: str(data.get(k, ""))[:2000] for k in keys}
        clean["_saved_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        clean["_zrodlo"] = "wizard (serwer lokalny)"
        (REPO_DIR / "profil.json").write_text(
            json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")
        (REPO_DIR / "profil.md").write_text(render_md(clean), encoding="utf-8")
        self._send(200, b"OK")


def main():
    ap = argparse.ArgumentParser(description="Wizard trenera biegowego (lokalny)")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    for port in range(args.port, args.port + 20):
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    else:
        sys.exit(f"Nie udało się znaleźć wolnego portu od {args.port}.")

    url = f"http://127.0.0.1:{port}/?t={TOKEN}"
    print("\n  Wizard trenera biegowego działa lokalnie:", flush=True)
    print(f"  {url}", flush=True)
    print("\n  Zostaw to okno otwarte, wypełnij formularz i kliknij", flush=True)
    print("  „Zapisz i wróć do agenta” — wynik zapisze się jako profil.md", flush=True)
    print("  w katalogu głównym repo. Zamknij okno (Ctrl+C), gdy skończysz.\n", flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nZatrzymano serwer wizarda.")


if __name__ == "__main__":
    main()
