from dataclasses import dataclass,field
from functools import total_ordering


@dataclass(unsafe_hash=True)
@total_ordering
class Person:
    id: str = field(hash=True)
    name: str = field(compare=False)
    age: int = field(compare=False)
    male: bool = field(compare=False,
                       default=True)

    def __lt__(self, o: object) -> bool:
        if not isinstance(o, Person):
            return NotImplemented

        return self.id < o.id
if __name__ == "__main__":
    p1 = Person("ABC", "Aladár", 16, True)
    p2 = Person("ABC", "Aladár2", 16)
    print(p1)
    print(p2)

@dataclass(unsafe_hash=True)
@total_ordering

class Book:
    isbn: str = field(hash=True)
    title: str = field(compare=False)
    author: str = field(compare=False)
    year: int = field(compare=False)

    def __lt__(self, o: object) -> bool:
        if not isinstance(o, Book):
            return NotImplemented
        return self.isbn < o.isbn
if __name__ == '__main__':
    p1 = Book("111-2-19-142340-0", "Harry Potter 2", "Bukta Botond", 1987)
    print(p1)


@dataclass(frozen=True, order=False)
class Dal:
    # A Dal "azonosítója" a cím és az előadó párosa.
    # Ez a két mező vesz részt a hashelésben és az egyenlőségi (==) ellenőrzésben.
    cim: str = field(compare=True, hash=True)
    eloado: str = field(compare=True, hash=True)

    # A kiadási év és a műfaj nem vesz részt az egyenlőségi/hash ellenőrzésben,
    # így különböző évekkel vagy műfajokkal rendelkező, de azonos cím/előadó párosítású dalok
    # egyenlőnek minősülnek.
    kiadasi_ev: int = field(compare=False, hash=False)
    mufaj: str = field(compare=False, hash=False, default="Pop")

    def __lt__(self, o: object) -> bool:
        """Kisebb mint összehasonlítás. Rendezés az Előadó, majd a Cím alapján."""
        if not isinstance(o, Dal):
            return NotImplemented

        # Elsődleges rendezés az előadó neve alapján
        if self.eloado != o.eloado:
            return self.eloado < o.eloado

        # Másodlagos rendezés a cím alapján (ha az előadó azonos)
        return self.cim < o.cim
if __name__ == "__main__":
    x1 = Dal("Bukta Botond", "Matyas Kiraly",2004, "pop" )
    print(x1)