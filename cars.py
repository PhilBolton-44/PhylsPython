class Vehicle:
    def __init__(self, make, model, rental_price_per_day ):
        self.make = make
        self.model = model
        self.rental_price_per_day = rental_price_per_day

class Car(Vehicle):
    def __init__(self, make, model, rental_price_per_day, seats):
        Vehicle.__init__(self, make, model, rental_price_per_day)
    def calculate_rental_cost(self,days):
        return self.rental_price_per_day * days

class Motorbike(Vehicle):
    def __init__(self, make, model, rental_price_per_day,engine_capacity ):
        Vehicle.__init__(self, make, model, rental_price_per_day)
        self.engine_capacity = engine_capacity
    def calculate_rental_cost(self,days):
        return self.rental_price_per_day * days

cars = Car("Ford","Mustang",1500,6)
print(f'Car rental cost for 3 days: {cars.calculate_rental_cost(3)}')
bike = Motorbike("Yamaha","92c",1500,'1500cc')
print(f'Bike rental cost for 3 days: {bike.calculate_rental_cost(3)}')
