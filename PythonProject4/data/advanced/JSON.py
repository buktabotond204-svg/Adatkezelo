import json
import os

from data.advanced import Generator
from data.advanced.Dclass import Person,Book,Dal

def write_people(people: list[Person],
                 path: str,
                 file_name: str = "people",
                 extension: str = ".json",
                 pretty: bool = True) -> None:
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, file_name + extension), "w") as file:
        json.dump([person.__dict__ for person in people], file, indent=2 if pretty else None)


def read_people(path: str,
                file_name: str = "people",
                extension: str = ".json") -> list[Person]:
    with open(os.path.join(path, file_name + extension)) as file:
        people = []
        objects = json.load(file)
        for obj in objects:
            # obj.keys()
            person = Person(obj["id"], obj["name"], obj["age"],
                            obj["male"])
            people.append(person)
        return people

if __name__ == "__main__":
    write_people(Generator.generate_people(1), "C:/hallgato",
                 pretty=True)
    for person in read_people("C:/hallgato"):
        print(person)

def write_books(books: list[Book],
                path: str,
                file_name: str = "books",
                extension: str = ".json",
                pretty: bool = True) -> None:
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
        json.dump([book.__dict__ for book in books], file,
                  indent=2 if pretty else None, ensure_ascii=False)


# JSON olvasás
def read_books(path: str,
               file_name: str = "books",
               extension: str = ".json") -> list[Book]:
    with open(os.path.join(path, file_name + extension), "r", encoding="utf-8") as file:
        objects = json.load(file)
        books = []
        for obj in objects:
            book = Book(obj["isbn"], obj["title"], obj["author"], obj["year"])
            books.append(book)
        return books
if __name__ == "__main__":
    path = "C:/hallgato"

    # 1️⃣ Könyvek generálása (ha van saját Generator)
    books_to_save = Generator.generate_books(1)  # ha nincs Generator, létre lehet hozni kézzel is:
    # books_to_save = [
    #     Book(1, "1984", "George Orwell", 1949),
    #     Book(2, "Brave New World", "Aldous Huxley", 1932),
    #     ...
    # ]

    # 2️⃣ Mentés JSON fájlba
    write_books(books_to_save, path, pretty=True)
    print(f"{len(books_to_save)} könyvet mentettünk a {path} mappába.")

    # 3️⃣ Beolvasás JSON fájlból
    loaded_books = read_books(path)
    print(f"{len(loaded_books)} könyvet olvastunk vissza:")

    # 4️⃣ Kiírás
    for book in loaded_books:
        print(book)

def write_songs_json(songs: list[Dal],
                     path: str,
                     file_name: str = "songs",
                     extension: str = ".json",
                     pretty: bool = True) -> None:
    os.makedirs(path, exist_ok=True)

    with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
        json.dump(
            [song.__dict__ for song in songs],
            file,
            indent=2 if pretty else None,
            ensure_ascii=False
        )


def read_songs_json(path: str,
                    file_name: str = "songs",
                    extension: str = ".json") -> list[Dal]:

    with open(os.path.join(path, file_name + extension), encoding="utf-8") as file:
        objects = json.load(file)
        songs = []

        for obj in objects:
            song = Dal(
                cim=obj["cim"],
                eloado=obj["eloado"],
                kiadasi_ev=int(obj["kiadasi_ev"]),
                mufaj=obj["mufaj"]
            )
            songs.append(song)

        return songs
if __name__ == "__main__":
    # 1 db teszt dal
    write_songs_json(Generator.generate_songs(1), "C:/hallgato", pretty=True)

    # visszaolvasás
    for song in read_songs_json("C:/hallgato"):
        print(song)
