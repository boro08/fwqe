
class BankAccount:
   
    def __init__(self, name, surname, age, money, credit):
        self.name = name
        self.surname = surname
        self.age = age
        self.money = money
        self.credit = credit

    
    def display_info(self):
        print(f"\n\nИНФОРМАЦИЯ О КЛИЕНТЕ БАНКА")
        print(f"Имя - {self.name}")
        print(f"Фамилия - {self.surname}")
        print(f"Возраст - {self.age}")
        print(f"Счет - {self.money}")
        print(f"Наличие кредитов - {self.credit}")

    #Метод пополнения
    def money_in(self):
        print("ПОПОЛНЕНИЕ СЧЕТА")
        sum = int(input(f"Какую сумму вы хотите пополнить на ваш счет?\nОтвет: "))  
        self.money += sum
        print(f"Операция завершена!\nВаш счет - {self.money}")

    #Метод снятия
    def money_out(self):
        print(f"СНЯТИЕ ДЕНЕГ СО СЧЕТА")
        sum = int(input(f"Какую сумму желаете снять?\nИТОГ - "))
        
        if sum < self.money:
            self.money -= sum
            print(f"Операция завершена!\n Ваш счет - {self.money}")  
        else:                                                       
            print(f" ! Недостаточно МАНИ!")

#Создание
# Объект - 1 
user_1 = BankAccount(
    name = "Anton",
    surname = "Vasin",
    age = 32,
    money = 15555,
    credit = "Отсуствует"
)

# Объект - 2
user_2 = BankAccount(
    name = "Andrey",
    surname = "Gubov",
    age = 43,
    money = 6535,
    credit = "Имеется - погашен"
)



BankAccount.money_out(user_2)    
BankAccount.display_info(user_2) 
