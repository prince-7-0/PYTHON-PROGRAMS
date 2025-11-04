class Car:
    def __init__(self,maker,made,year):
        self.maker = maker
        self.made = made
        self.year = year
        self.running = False

    def start(self):
        self.running = True
        print("Car is in running stage")

    def stop(self):
        self.running = False
        print("Car is in stop position")

my_car = Car("Toyota","Innova",2025)
my_car.start()
my_car.stop()
