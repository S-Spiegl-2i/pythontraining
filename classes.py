class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model 

    def moves(self): 
        print('Moves along..') 

    def get_make_model(self):
        print(f"I'm a {self.make} {self.model}.")

    def some_random_method(self):
        print(f"The {self.make} {self.model} moves along")

my_car = Vehicle('Citroen', 'Berlingo')

# print(my_car.make)
# print(my_car.model)
my_car.get_make_model()
my_car.moves()

your_car = Vehicle ('Ford', 'Fiesta')
# your_car.get_make_model()
# your_car.moves()
your_car.some_random_method()

class Airplane(Vehicle):

    def __init__(self, make, model, id):
        super().__init__(make, model)
        self.id = id 

    def moves(self):
        print('Flies along...')

class Van(Vehicle):
    def moves(self):
        print('Rumbles along...')

class GolfCart(Vehicle):
    pass

tupelov = Airplane('Tupelov', 'TU-144', 'N-273746')
ford = Van('Ford', 'Transit')
golfWagon = GolfCart('Yamaha', 'GC100')

# below replaced with loop

# tupelov.get_make_model()
# tupelov.moves()
# ford.get_make_model()
# ford.moves()
# golfWagon.get_make_model()
# golfWagon.moves()

for v in (my_car, tupelov, ford, golfWagon):

    v.get_make_model()
    v.moves()

