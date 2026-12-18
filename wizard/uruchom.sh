#!/bin/sh
# Wizard trenera biegowego — serwer lokalny (tylko 127.0.0.1, nic do internetu).
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
  exec python3 serwer.py "$@"
elif command -v python >/dev/null 2>&1; then
  exec python serwer.py "$@"
else
  echo "Nie znaleziono Pythona. Zainstaluj go albo otwórz sam index.html (zapisz potem pobrany profil.md)."
  exit 1
fi
