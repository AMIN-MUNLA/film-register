# Filmregister

Filmregister är ett mindre kommandoradsprogram skrivet i Python. Programmet
lagrar filmer som objekt och låter användaren lägga till, visa och söka efter
filmer genom en meny.

## Funktioner

- Lägg till en film med titel, genre och år.
- Visa alla registrerade filmer.
- Sök efter en film eller en del av en filmtitel.
- Hantera tom inmatning, felaktiga årtal och ogiltiga menyval.

## Köra programmet

Python 3 krävs. Öppna en terminal i projektmappen och kör:

```bash
python3 main.py
```

## Programmets struktur

- Klassen `Movie` representerar en film.
- Listan `movies` lagrar de filmobjekt som skapas.
- Funktionerna ansvarar för inmatning, validering, menyhantering och programmets
  olika funktioner.
- En `while`-loop håller menyn aktiv tills användaren väljer att avsluta.
