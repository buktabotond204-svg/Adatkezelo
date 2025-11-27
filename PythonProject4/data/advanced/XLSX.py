import openpyxl
from data.advanced import Generator
from data.advanced.Dclass import Person,Book,Dal
from openpyxl import Workbook, load_workbook
def write_people_excel(people: list[Person], wb: Workbook) -> None:
    ws = wb.active
    ws.title = "People"
    ws.append(["id", "name", "age", "male"])  # fejléc

    for person in people:
        ws.append([person.id, person.name, person.age, person.male])


# 📖 Személyek olvasása Excel-fájlból
def read_people_excel(wb: Workbook) -> list[Person]:
    ws = wb.active
    people = []
    first_row = True
    for row in ws.iter_rows(values_only=True):
        if first_row:  # Fejléc kihagyása
            first_row = False
            continue
        id_, name, age, male = row
        # bool érték visszaállítása, ha stringként olvasódik vissza
        male = str(male).lower() == "true"
        people.append(Person(id_, name, int(age), male))
    return people


# 🧩 Fő futtatási rész
if __name__ == "__main__":
    wb = Workbook()

    # 10 darab magyar név generálása
    people = Generator.generate_people(5, unique=True)

    # Excelbe írás
    write_people_excel(people, wb)

    # Visszaolvasás Excelből
    for p in read_people_excel(wb):
        print(p)

    # Fájl mentése
    wb.save("C:/hallgato/people.xlsx")
    print("\n✅ Emberek sikeresen mentve ide: C:/hallgato/people.xlsx")



def write_books_excel(books: list[Book], wb: Workbook) -> None:
    ws = wb.active
    ws.title = "Books"
    ws.append(["isbn", "title", "author", "year"])  # fejléc

    for book in books:
        ws.append([book.isbn, book.title, book.author, book.year])


# 📖 Könyvek olvasása Excel-fájlból
def read_books_excel(wb: Workbook) -> list[Book]:
    ws = wb.active
    books = []
    first_row = True
    for row in ws.iter_rows(values_only=True):
        if first_row:  # fejléc kihagyása
            first_row = False
            continue
        isbn, title, author, year = row
        books.append(Book(isbn, title, author, int(year)))
    return books


# 🧩 Fő futtatási rész
if __name__ == "__main__":
    wb = Workbook()

    # 10 darab magyar nyelvű könyv generálása
    books = Generator.generate_books(3, unique=True)

    # Könyvek beírása Excelbe
    write_books_excel(books, wb)

    # Könyvek visszaolvasása Excelből (még mentés előtt is működik)
    for b in read_books_excel(wb):
        print(b)

    # Fájl mentése
    wb.save("C:/hallgato/books.xlsx")
    print("\n✅ Könyvek sikeresen mentve ide: C:/hallgato/books.xlsx")


def write_songs_excel(songs: list[Dal], wb: Workbook) -> None:
    ws = wb.active
    ws.title = "Songs"
    ws.append(["cim", "eloado", "kiadasi_ev", "mufaj"])  # fejléc

    for song in songs:
        ws.append([song.cim, song.eloado, song.kiadasi_ev, song.mufaj])
def read_songs_excel(wb: Workbook) -> list[Dal]:
    ws = wb.active
    songs = []
    first_row = True

    for row in ws.iter_rows(values_only=True):
        if first_row:       # Fejléc kihagyása
            first_row = False
            continue

        cim, eloado, kiadasi_ev, mufaj = row
        song = Dal(
            cim=cim,
            eloado=eloado,
            kiadasi_ev=int(kiadasi_ev),
            mufaj=mufaj
        )
        songs.append(song)

    return songs
if __name__ == "__main__":
    wb = Workbook()

    # 5 dal generálása
    songs = Generator.generate_songs(5, unique=True)

    # Excelbe írás
    write_songs_excel(songs, wb)

    # Visszaolvasás Excelből
    for s in read_songs_excel(wb):
        print(s)

    # Mentés
    wb.save("C:/hallgato/songs.xlsx")
    print("\n✅ Dalok sikeresen mentve ide: C:/hallgato/songs.xlsx")