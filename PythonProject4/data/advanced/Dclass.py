from functools import total_ordering


@total_ordering
class Person:
    id: str
    name: str
    age: int
    male: bool

    def __init__(self, id: str, name: str, age: int, male: bool = True) -> None:
        self.id = id
        self.name = name
        self.age = age
        self.male = male

    def __str__(self) -> str:
        return "#{id}: {name} ({age}, {male})".format(
            id=self.id,
            name=self.name,
            age=self.age,
            male=self.male
        )

    def __eq__(self, o: object) -> bool:
        return isinstance(o, Person) and self.id == o.id

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self.id < other.id

    def __hash__(self) -> int:
        return self.id.__hash__()

    def __repr__(self):
        return f"Person(id={self.id}, name='{self.name}', age={self.age}, male={self.male})"

if __name__ == "__main__":
    p1 = Person(id="123456AB", name="Teszt Elek", age=19)
    p2 = Person(id="123456AB1", name="Teszt Elek2", age=20, male=False)
    print(p1)
    print(p2)


@total_ordering
class Book:
    isbn: str
    title: str
    author: str
    year: int

    def __init__(self, isbn: str, title: str, author: str, year: int) -> None:
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year

    def __str__(self) -> str:
        return "#{isbn}: '{title}' by {author} ({year})".format(
            isbn=self.isbn,
            title=self.title,
            author=self.author,
            year=self.year
        )

    def __eq__(self, o: object) -> bool:
        return isinstance(o, Book) and self.isbn == o.isbn

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return self.isbn < other.isbn

    def __hash__(self) -> int:
        return self.isbn.__hash__()

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', author='{self.author}', year={self.year})"
if __name__ == '__main__':
    p2 = Book(isbn="111-2-19-142340-0", title="Harry Potter 2", author="Bukta Botond", year=999)
    print(p2)


class Dal:
    """Egy zenei dal reprezentálása címmel, előadóval és kiadási évvel."""
    cim: str
    eloado: str
    kiadasi_ev: int
    mufaj: str

    def __init__(self, cim: str, eloado: str, kiadasi_ev: int, mufaj: str = "Pop") -> None:
        """Inicializálja a Dal objektumot."""
        self.cim = cim
        self.eloado = eloado
        self.kiadasi_ev = kiadasi_ev
        self.mufaj = mufaj

    def __str__(self) -> str:
        """Emberi olvasásra szánt string reprezentáció."""
        return "{eloado} - \"{cim}\" ({ev}, Műfaj: {mufaj})".format(
            eloado=self.eloado,
            cim=self.cim,
            ev=self.kiadasi_ev,
            mufaj=self.mufaj
        )

    def __eq__(self, o: object) -> bool:
        """Két Dal objektum egyenlőségének ellenőrzése (azonos előadó és cím)."""
        # A dalt az előadó és a cím párosa azonosítja
        return (isinstance(o, Dal) and
                self.eloado == o.eloado and
                self.cim == o.cim)

    def __lt__(self, other: object) -> bool:
        """Kisebb mint összehasonlítás (az előadó alapján)."""
        if not isinstance(other, Dal):
            return NotImplemented
        # Összehasonlítás az előadó neve alapján
        return self.eloado < other.eloado

    def __hash__(self) -> int:
        """Hash érték generálása az egyenlőségi ellenőrzéshez használt kulcsokból (előadó, cím)."""
        return hash((self.eloado, self.cim))

    def __repr__(self):
        """Fejlesztői (debug) string reprezentáció, amelyből az objektum újra létrehozható."""
        return f"Dal(cim='{self.cim}', eloado='{self.eloado}', kiadasi_ev={self.kiadasi_ev}, mufaj='{self.mufaj}')"
if __name__ == '__main__':
    x1 = Dal("Valaki mondja meg", eloado="Bukta Botond", kiadasi_ev=2004, mufaj="Hip Hop")
    print(x1)
