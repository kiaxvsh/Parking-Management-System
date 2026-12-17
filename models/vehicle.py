
class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, plate_number, owner_name, brand, color):
        self._plate_number = plate_number
        self._owner_name = owner_name
        self._brand = brand
        self._color = color

    @property
    def plate_number(self):
        return self._plate_number

    @property
    def owner_name(self):
        return self._owner_name

    @property
    def brand(self):
        return self._brand

    @property
    def color(self):
        return self._color

    @property
    def vehicle_type(self):
        return "Vehicle"

    def get_hourly_rate(self):
        return 5

    def get_details(self):
        return {
            "plate_number": self.plate_number,
            "owner_name": self.owner_name,
            "brand": self.brand,
            "color": self.color,
            "vehicle_type": self.vehicle_type
        }


class Car(Vehicle):
    @property
    def vehicle_type(self):
        return "Car"

    def get_hourly_rate(self):
        return 5


class Motorcycle(Vehicle):
    @property
    def vehicle_type(self):
        return "Motorcycle"

    def get_hourly_rate(self):
        return 3


class Truck(Vehicle):
    @property
    def vehicle_type(self):
        return "Truck"

    def get_hourly_rate(self):
        return 8
