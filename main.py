class BMW:
    def fuel_type(self):
        return "This BMW runs on Diesel or Electric."
    def max_speed(self):
        return "The BMW max speed is 250 km/h."
class Ferrari:
    def fuel_type(self):
        return "This Ferrari runs on High-Octane Petrol."

    def max_speed(self):
        return "The Ferrari max speed is 340 km/h."
beamer = BMW()
f_car = Ferrari()
for car in (beamer, f_car):
    print(f"Brand: {car.__class__.__name__}")
    print(car.fuel_type())
    print(car.max_speed())
    print("-" * 10)
