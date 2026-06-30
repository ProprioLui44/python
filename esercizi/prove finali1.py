class Book:
    def __init__(self,title,author,publishingHouse,price):
        self.title = title
        self.author = author
        self.publishingHouse = publishingHouse
        self.__price = price

        def get_Price(self):
            return self._price(self, price)
        
        def set_price(self, price):
            self._price = price

class Catalogue:
    def __init__(self, name, description, bookList, totValue):
        self.name = name
        self.description = description
        self.bookList = bookList
        self.__totValue = totValue

        def get_totValue(self):
            return self._totValue(self, totValue)
        
        def set_totValue(self,totValue):
            self._totValue = totValue

        def __eq__(self, other):
            if isinstance(other, Catalogue):
                if (self.name == other.name and self.description == other.description and self.bookList == other.bookList and self._totValue == other._totValue):
                    return True
                else:
                    return False
            else:
                return False
                
        def __add__(self, other):
            if isinstance(other, Catalogue):
                sum = self.catalogue + other.catalogue
                return sum
            else:
                print("sum not possible")
                return None
            
        def addElement(self, book):
            self.bookList.append(book)
            self.__totValue = self.__totValue + book.get_Price()

        def removeElement(self, book):
            self.bookList.remove(book)
            self.__totValue = self.__totValue - book.get_Price()

b1 = Book("Il Signore degli Anelli", "J.R.R. Tolkien", "Bompiani", 20)
b2 = Book("Il Codice Da Vinci", "Dan Brown", "Mondadori", 15)
print(b1.title)
print(b1.author)
print(b2.title)
print(b2.author)