#Class книги
class Book:
   
    def __init__(self, title, author, year, isbn, pages):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.pages = pages
        self.check = True  

    #Метод вывода
    def display_info(self):
        print(f"\n\nИНФОРМАЦИЯ О КНИГЕ")
        print(f"Название - {self.title}")
        print(f"Автор - {self.author}")
        print(f"Год издания - {self.year}")
        print(f"ISBN номер - {self.isbn}")
        print(f"Количество страниц: {self.pages}")

    #Метод взятия
    def borrow_book(self):
        print(f"Смена статуса {self.title}")
        
        if self.check:
            self.check = False
            print("Книга выдана")                   
        else:                                      
            print("Книгу не дадут") 

    #Метод возврата
    def return_book(self):
        print(f"Меняем статус доступности книги {self.title}")

        if not self.check:  
            self.check = True 
            print("Книга возвращена в библиотеку")            
        else:                                                   
            print("Книга уже в библиотеке, нечего возвращать")
                
#Создание
# Объект - 1 
book_1 = Book(
    title = "Капитанская Дочь",
    author = "Александр Пушкин",
    year = 1892,
    isbn = "978-5-17-090879-1",
    pages = 312
)

# Объект - 2
book_2 = Book(
    title = "Война и мир",
    author = "Лев Дробышев",
    year = 1932,
    isbn = "978-5-389-06204-3",
    pages = 1013
)



Book.return_book(book_2)   
Book.display_info(book_2)  

