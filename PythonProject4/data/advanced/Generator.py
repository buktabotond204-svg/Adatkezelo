from faker import Faker
from advanced.Dclass import Person,Book,Dal

def generate_people(n: int, male_ratio: float = 0.5,
                    locale: str = "en_US",
                    unique: bool = False,
                    min_age: int = 0,
                    max_age: int = 100) -> list[Person]:

    assert n > 0
    assert 0 <= male_ratio <= 1
    assert min_age >= 0
    assert min_age <= max_age <= 100

    people = []
    fake = Faker(locale)

    for i in range(n):
        male = random.random() < male_ratio
        if unique:
            name = fake.unique.name_male() if male else fake.unique.name_female()
        else:
            name = fake.name_male() if male else fake.name_female()

        person = Person(
            f"P-{str(i + 1).zfill(6)}",
            name,
            random.randint(min_age, max_age),
            male
        )
        people.append(person)

    return people


if __name__ == "__main__":
    for person in generate_people(20, 0.4, "en_US", True, 1, 10):
        print(person)


def generate_books(n: int,
                   unique: bool = False,
                   min_year: int = 1900,
                   max_year: int = 2025) -> list[Book]:
    assert n > 0
    assert min_year <= max_year

    fake = Faker("hu_HU")
    books = []

    for i in range(n):
        # Faker alapú adatok generálása
        isbn = fake.isbn13(separator="-")

        if unique:
            title = fake.unique.sentence(nb_words=random.randint(2, 5)).rstrip(".")
            author = fake.unique.name()
        else:
            title = fake.sentence(nb_words=random.randint(2, 5)).rstrip(".")
            author = fake.name()

        year = random.randint(min_year, max_year)

        # Book példány létrehozása
        book = Book(isbn, title, author, year)
        books.append(book)

    return books
if __name__ == "__main__":
    books = generate_books(5, unique=True)
    for b in books:
        print(b)
from faker import Faker
import random

def generate_songs(n: int,
                   unique: bool = False,
                   min_year: int = 1900,
                   max_year: int = 2025) -> list[Dal]:
    assert n > 0
    assert min_year <= max_year

    fake = Faker("hu_HU")
    songs = []

    for _ in range(n):
        # Faker alapú adatok
        if unique:
            cim = fake.unique.sentence(nb_words=random.randint(2, 4)).rstrip(".")
            eloado = fake.unique.name()
        else:
            cim = fake.sentence(nb_words=random.randint(2, 4)).rstrip(".")
            eloado = fake.name()

        kiadasi_ev = random.randint(min_year, max_year)

        # Műfajok listája (tetszés szerint bővíthető)
        mufajok = ["Pop", "Rock", "Hip Hop", "Jazz", "Metal", "EDM", "R&B", "Rap"]
        mufaj = random.choice(mufajok)

        # Dal objektum létrehozása
        dal = Dal(cim=cim, eloado=eloado, kiadasi_ev=kiadasi_ev, mufaj=mufaj)
        songs.append(dal)

    return songs


if __name__ == "__main__":
    songs = generate_songs(5, unique=True)
    for s in songs:
        print(s)
