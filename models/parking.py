
class Parking:
    """Manages parking spaces and parked vehicles."""

    def __init__(self, capacity=50):
        self.capacity = capacity
        self.occupied_spaces = {}

    def park_vehicle(self, ticket):
        plate = ticket.vehicle.plate_number

        if plate in self.occupied_spaces:
            return False

        if len(self.occupied_spaces) >= self.capacity:
            return False

        occupied_numbers = {
            item.spot_number for item in self.occupied_spaces.values()
        }

        for number in range(1, self.capacity + 1):
            if number not in occupied_numbers:
                ticket.spot_number = number
                self.occupied_spaces[plate] = ticket
                return True

        return False

    def remove_vehicle(self, plate_number):
        return self.occupied_spaces.pop(plate_number, None)

    def available_spaces(self):
        return self.capacity - len(self.occupied_spaces)

    def get_parked_vehicles(self):
        return list(self.occupied_spaces.values())

    def find_vehicle(self, plate_number):
        return self.occupied_spaces.get(plate_number)
