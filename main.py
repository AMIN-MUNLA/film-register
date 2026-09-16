class Movie:
    def __init__(self, title, genre, year):
        self.title = title
        self.genre = genre
        self.year = year

    def show(self):
        print(self.title, "-", self.genre, "-", self.year)


def read_required_text(message):
    # Fråga igen om användaren lämnar fältet tomt.
    while True:
        value = input(message).strip()

        if value != "":
            return value

        print("Fältet får inte vara tomt. Försök igen.")


def read_year():
    # Kontrollera att året är ett heltal inom registrets valda intervall.
    while True:
        try:
            year = int(input("Ange år: "))

            if year >= 1888 and year <= 2100:
                return year

            print("Ange ett år mellan 1888 och 2100.")
        except ValueError:
            print("Året måste anges med siffror.")


def add_movie(movies):
    title = read_required_text("Ange titel: ")
    genre = read_required_text("Ange genre: ")
    year = read_year()

    movie = Movie(title, genre, year)
    movies.append(movie)
    print("Filmen har lagts till.")


def show_movies(movies):
    if len(movies) == 0:
        print("Det finns inga filmer i registret.")
        return

    for movie in movies:
        movie.show()


def search_movies(movies):
    if len(movies) == 0:
        print("Det finns inga filmer att söka efter.")
        return

    search_text = read_required_text("Ange titel eller del av titel: ").lower()
    found = False

    for movie in movies:
        if search_text in movie.title.lower():
            movie.show()
            found = True

    if found == False:
        print("Ingen film hittades.")


# Filmerna sparas i listan medan programmet körs, inte i en fil.
movies = []

while True:
    print("\n--- FILMREGISTER ---")
    print("1. Lägg till film")
    print("2. Visa alla filmer")
    print("3. Sök efter film")
    print("4. Avsluta")
    choice = input("Välj ett alternativ: ").strip()

    if choice == "1":
        add_movie(movies)
    elif choice == "2":
        show_movies(movies)
    elif choice == "3":
        search_movies(movies)
    elif choice == "4":
        print("Programmet avslutas.")
        break
    else:
        print("Ogiltigt val. Välj 1, 2, 3 eller 4.")
