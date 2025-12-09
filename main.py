def load_movies(filename):
    movies = []

    with open(filename, "r", encoding = "utf-8") as f:
        lines = f.readlines()

    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue

        parts = line.split(",")
        if len(parts) != 4:
            continue

        title = parts[0].strip()
        year_str = parts[1].strip()
        genre = parts[2].strip()
        rating_str = parts[3].strip()

        try:
            year = int(year_str)
            rating = float(rating_str)

        except ValueError:
            continue

        movie = {
            "title": title,
            "year": year,
            "genre": genre,
            "rating": rating,
        }
        movies.append(movie)

    return movies

def print_menu():
    print("Movie Recommender")
    print("-----------------")
    print("1. Show all movies")
    print("2. Search by genre")
    print("3. Search by year")
    print("4. Search by minimum rating")
    print("5. Recommend movies")
    print("6. Exit")

def show_all_movies(movies):
    for m in movies:
        print(f"{m['title']} ({m['year']}) - {m['genre']} - Rating: {m['rating']}")


def search_by_genre(movies):
    g = input("Enter genre: ").strip()
    matched = []

    for m in movies:
        if m["genre"].lower() == g.lower():
            matched.append(m)

    if not matched:
        print("No movies found in this genre.")
    else:
        for m in matched:
            print(f"{m['title']} ({m['year']}) - Rating: {m['rating']}")


def search_by_year(movies):
    y_str = input("Enter year: ").strip()
    y = int(y_str)

    matched = []
    for m in movies:
        if m["year"] == y:
            matched.append(m)

    if not matched:
        print("No movies found in this year.")
    else:
        for m in matched:
            print(f"{m['title']} ({m['year']}) - Rating: {m['rating']}")



def search_by_min_rating(movies):
    r_str = input("Enter minimum rating: ").strip()
    r = float(r_str)

    matched = []
    for m in movies:
        if m["rating"] >= r:
            matched.append(m)

    if not matched:
        print("No movies found with this rating score.")
    else:
        for m in matched:
            print(f"{m['title']} ({m['year']}) - Rating: {m['rating']}")



def recommend_movies(movies):
    fav_genre = input("Enter your favourite genre: ").strip().lower()

    # Step 2: Filter by genre
    matched = []
    for m in movies:
        if m["genre"].lower() == fav_genre:
            matched.append(m)

    if not matched:
        print("No movies found in that genre. Try another one.")
        return

    # Step 3: Sort by rating (descending)
    sorted_movies = sorted(matched, key=lambda m: m["rating"], reverse=True)

    # Step 4: Print top N (3 recommended)
    print("Top recommendations:")
    for m in sorted_movies[:3]:
        print(f"{m['title']} ({m['year']}) - Rating: {m['rating']}")


def main():
    movies = load_movies("movies.csv")

    if not movies:
        print("No movies loaded. Check movies.csv.")
        return

    # LOOP until user chooses Exit
    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            show_all_movies(movies)

        elif choice == "2":
            search_by_genre(movies)

        elif choice == "3":
            search_by_year(movies)

        elif choice == "4":
            search_by_min_rating(movies)
            pass

        elif choice == "5":
            recommend_movies(movies)
            pass

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")



if __name__ == "__main__":
    main()