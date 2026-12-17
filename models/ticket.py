
from datetime import datetime
import math


class Ticket:
    """Represents a parking ticket."""

    def __init__(self, ticket_id, vehicle, spot_number):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.spot_number = spot_number
        self.entry_time = datetime.now()
        self.exit_time = None
        self.total_cost = 0
        self.discount = 0
        self.is_paid = False

    def calculate_cost(self, discount=0):
        end_time = self.exit_time or datetime.now()

        duration = end_time - self.entry_time
        hours = max(1, math.ceil(duration.total_seconds() / 3600))

        hourly_rate = self.vehicle.get_hourly_rate()
        original_cost = hours * hourly_rate

        self.discount = max(0, min(discount, 100))
        self.total_cost = original_cost * (1 - self.discount / 100)

        return round(self.total_cost, 2)

    def close_ticket(self):
        self.exit_time = datetime.now()
        return self.calculate_cost()

    def mark_as_paid(self):
        self.is_paid = True
