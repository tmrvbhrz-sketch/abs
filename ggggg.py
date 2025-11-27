from operator import contains


class User:
    def __init__(self,name,phone,seria,age):
        self.name=name
        self.phone=phone
        self.seria=seria
        self.age=age


class Car:
    def __init__(self,model,brand,year,seria):
        self.model=model
        self.brand=brand
        self.year=year
        self.seria=seria
        self.is_activate=True


class Order:
    def __init__(self,user_id,car_id,date_start,date_end):
        self.user_id=user_id
        self.car_id=car_id
        self.date_start=date_start
        self.date_end=date_end
        self.is_active=True


class Park:
    def __init__(self,title):
        self.title=title
        self.users=[]
        self.cars=[]
        self.orders=[]

class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def add_car_input(self):
        print("=== Mashina qo‘shish ===")
        model = input("Model: ")
        brand = input("Brand: ")
        year = int(input("Yili: "))
        seria = input("Seriya raqami: ")

        car = Car(model, brand, year, seria)
        self.cars.append(car)

        print(f"\n {brand} {model} parkgа qo‘shildi!\n")

    def show_cars(self):
        if not self.cars:
            print("Parkda hech qanday mashina yo‘q.")
            return

        print("\n=== Parkdagi mashinalar ===")
        for i, car in enumerate(self.cars, 1):
            print(f"{i}. {car.brand} {car.model} | {car.year} | {car.seria}")


