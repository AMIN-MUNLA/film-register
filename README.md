# Film Register

A small Python command-line application for managing a movie catalogue. The project demonstrates object-oriented programming, input validation and menu-driven control flow. The application interface is in Swedish.

## Features

- Add movies with a title, genre and release year.
- Display all registered movies.
- Search by full or partial title (case-insensitive).
- Validate required fields, integer years (1888–2100) and menu selections.
- Handle empty catalogues and searches with no matches.

## Getting started

Requires Python 3. No third-party dependencies.

```bash
git clone https://github.com/AMIN-MUNLA/film-register.git
cd film-register
python main.py
```

On systems where Python 3 is invoked as `python3`, use `python3 main.py` instead.

## Project structure

| Component | Responsibility |
| --- | --- |
| `Movie` | Represents a movie and displays its details. |
| `read_required_text`, `read_year` | Validate user input. |
| `add_movie`, `show_movies`, `search_movies` | Implement catalogue operations. |
| Main menu loop | Dispatches operations until the user exits. |

## Manual verification checklist

- Add a valid movie and display it.
- Search using a partial title with different capitalization.
- Enter an empty title, a non-numeric year or an out-of-range year.
- Try an invalid menu option and exit normally.

These are suggested manual checks, not automated test results.

## Limitations

Movies are stored in memory only. Data is lost when the application exits. No database or external service is required.

## Technologies

Python · OOP · CLI · Input validation
