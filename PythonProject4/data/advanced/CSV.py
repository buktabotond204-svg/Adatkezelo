import csv
import os

from data.advanced import Generator
from data.advanced.Dclass import Person,Book,Dal


def write_people(people: list[Person],
                 path: str,
                 file_name: str = "people",
                 extension: str = ".csv",
                 heading: bool = True,
                 delimiter: str = ";") -> None:
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, file_name + extension), "w",
              newline="\n") as file:
        writer = csv.DictWriter(file, delimiter=delimiter,
                    fieldnames=["id", "name", "age", "male"])
        if heading:
            writer.writeheader()
        for person in people:
            writer.writerow(person.__dict__)

def read_people(path: str,
                 file_name: str = "people",
                 extension: str = ".csv",
                 delimiter: str = ";") -> None:
    with open(os.path.join(path, file_name + extension),
              newline="\n") as file:
        rows = csv.DictReader(file, delimiter=delimiter)
        people = []
        for row in rows:
            people.append(
                Person(row["id"], row["name"], int(row["age"]),
                       bool(row["male"]))
            )
        return people

if __name__ == "__main__":
    p = Person("P-00000", "Teszt Elek", 2, True)
    print(p.__dict__)

    people = Generator.generate_people(10)
    write_people(people, "C:/hallgato")
    people = read_people("C:/hallgato")
    for person in people:
        print(person)
    for person in read_people("C:/hallgato"):
        print(person)

def write_books(books: list[Book],
                path: str,
                file_name: str = "books",
                extension: str = ".csv",
                heading: bool = True,
                delimiter: str = ";") -> None:
    """Book lista CSV-be írása."""
    os.makedirs(path, exist_ok=True)

    with open(os.path.join(path, file_name + extension), "w", newline="\n") as file:
        writer = csv.DictWriter(file, delimiter=delimiter,
                                fieldnames=["isbn", "title", "author", "year"])
        if heading:
            writer.writeheader()
        for book in books:
            writer.writerow(book.__dict__)


def read_books(path: str,
               file_name: str = "books",
               extension: str = ".csv",
               delimiter: str = ";") -> list[Book]:
    """Book lista olvasása CSV-ből."""
    with open(os.path.join(path, file_name + extension), newline="\n") as file:
        rows = csv.DictReader(file, delimiter=delimiter)
        books = []
        for row in rows:
            books.append(
                Book(
                    row["isbn"],
                    row["title"],
                    row["author"],
                    int(row["year"])
                )
            )
        return books


# Példa használat
if __name__ == "__main__":
    books = Generator.generate_books(2, unique=True)
    write_books(books, "C:/hallgato")
    read_books_list = read_books("C:/hallgato")

    for book in read_books_list:
        print(book)

def write_songs(songs: list[Dal],
                path: str,
                file_name: str = "songs",
                extension: str = ".csv",
                heading: bool = True,
                delimiter: str = ";") -> None:
    os.makedirs(path, exist_ok=True)

    with open(os.path.join(path, file_name + extension), "w",
              newline="\n", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            delimiter=delimiter,
            fieldnames=["cim", "eloado", "kiadasi_ev", "mufaj"]
        )

        if heading:
            writer.writeheader()

        for song in songs:
            writer.writerow(song.__dict__)


def read_songs(path: str,
               file_name: str = "songs",
               extension: str = ".csv",
               delimiter: str = ";") -> list[Dal]:

    with open(os.path.join(path, file_name + extension),
              newline="\n", encoding="utf-8") as file:

        rows = csv.DictReader(file, delimiter=delimiter)
        songs = []

        for row in rows:
            songs.append(
                Dal(
                    cim=row["cim"],
                    eloado=row["eloado"],
                    kiadasi_ev=int(row["kiadasi_ev"]),
                    mufaj=row["mufaj"]
                )
            )

        return songs
if __name__ == "__main__":
    # Dal példány
    d = Dal("Kék Ég", "Teszt Elek", 2020, "Pop")
    print(d.__dict__)

    # Generálunk 5 dalt
    songs = Generator.generate_songs(5, unique=True)

    # Kiírjuk CSV-be
    write_songs(songs, "C:/hallgato")

    # Beolvassuk CSV-ből
    songs2 = read_songs("C:/hallgato")

    # Kiírjuk őket
    for s in songs2:
        print(s)