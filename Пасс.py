#Класс Пасс

class Passport:
   
    def __init__(self, surname, name, lastname, series, number, birth_date):
        self.surname = surname
        self.name = name
        self.lastname = lastname
        self.series = series
        self.number = number
        self.birth_date = birth_date

    #Метод вывода
    def display_info(self):
        print(f"Паспортные данные: {self.surname} {self.name} {self.lastname}")
        print(f"Серия: {self.series}, Номер: {self.number}")
        print(f"Дата рождения: {self.birth_date}")
        print("*" * 30,"\n")

#Создание
# Объект - 1
passport1 = Passport(
    surname = None, #// Не имеется
    name = "Василий",
    lastname = "Антонович",
    series = "7522",
    number = "857515",
    birth_date = "05.03.2001"
)

# Объект - 2
passport2 = Passport(
    surname = "Антонова",
    name = "Марусия",
    lastname = "Дмитриевна",
    series = "4144",
    number = "15352",
    birth_date = "07.03.1999"
)

Passport.display_info(passport1)
Passport.display_info(passport2)



