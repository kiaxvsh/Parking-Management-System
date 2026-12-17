
from datetime import datetime
import math

from database.database import Database
from models.vehicle import Car, Motorcycle, Truck
from utils.validator import (
    validate_plate,
    validate_name,
    validate_discount
)
from utils.logger import setup_logger


class ParkingService:
    """Business logic for vehicle entry, exit and payments."""

    def __init__(self, capacity=50):
        self.database = Database()
        self.capacity = capacity
        self.logger = setup_logger()

    def register_entry(self, plate, owner, brand, vehicle_color, vehicle_type):
        plate = plate.strip().upper()

        if not all([
            plate, owner.strip(), brand.strip(), vehicle_color.strip()
        ]):
            return {"success": False, "message": "All fields are required."}

        if not validate_plate(plate):
            return {"success": False, "message": "Invalid plate number."}

        if not validate_name(owner):
            return {"success": False, "message": "Invalid owner name."}

        active = self.database.find_active_vehicle(plate)
        if active:
            return {"success": False, "message": "Vehicle is already parked."}

        active_vehicles = self.database.get_active_vehicles()

        if len(active_vehicles) >= self.capacity:
            return {"success": False, "message": "Parking is full."}

        occupied = {item["spot_number"] for item in active_vehicles}
        spot = next(
            (number for number in range(1, self.capacity + 1)
             if number not in occupied),
            None
        )

        vehicle_classes = {
            "Car": Car,
            "Motorcycle": Motorcycle,
            "Truck": Truck
        }

        vehicle_class = vehicle_classes.get(vehicle_type)

        if vehicle_class is None:
            return {"success": False, "message": "Invalid vehicle type."}

        vehicle = vehicle_class(
            plate,
            owner.strip(),
            brand.strip(),
            vehicle_color.strip()
        )

        record_id = self.database.add_vehicle(vehicle, spot)

        if record_id is None:
            self.logger.error("Failed to register vehicle: %s", plate)
            return {"success": False, "message": "Could not register vehicle."}

        self.logger.info(
            "Vehicle entered | Plate: %s | Type: %s | Spot: %s",
            plate, vehicle_type, spot
        )

        return {
            "success": True,
            "message": "Vehicle registered successfully.",
            "record_id": record_id,
            "spot_number": spot
        }

    def register_exit(self, plate, discount=0):
        plate = plate.strip().upper()

        if not validate_plate(plate):
            return {"success": False, "message": "Invalid plate number."}

        if not validate_discount(discount):
            return {
                "success": False,
                "message": "Discount must be between 0 and 100."
            }

        discount = float(discount)

        record = self.database.find_active_vehicle(plate)

        if not record:
            return {"success": False, "message": "Active vehicle not found."}

        entry_time = datetime.fromisoformat(record["entry_time"])
        exit_time = datetime.now()
        duration = exit_time - entry_time
        hours = max(1, math.ceil(duration.total_seconds() / 3600))

        hourly_rates = {
            "Car": 5,
            "Motorcycle": 3,
            "Truck": 8
        }

        rate = hourly_rates.get(record["vehicle_type"], 5)
        original_cost = hours * rate
        total_cost = round(original_cost * (1 - discount / 100), 2)

        updated = self.database.close_vehicle_record(
            record["id"], total_cost, discount
        )

        if not updated:
            return {
                "success": False,
                "message": "Could not close parking record."
            }

        self.logger.info(
            "Vehicle exited | Plate: %s | Hours: %s | Cost: %.2f",
            plate, hours, total_cost
        )

        return {
            "success": True,
            "message": "Vehicle exit registered.",
            "plate_number": plate,
            "duration_hours": hours,
            "hourly_rate": rate,
            "discount": discount,
            "total_cost": total_cost,
            "record_id": record["id"]
        }

    def register_payment(self, record_id):
        success = self.database.mark_as_paid(record_id)

        if success:
            self.logger.info("Payment completed | Record ID: %s", record_id)
            return {
                "success": True,
                "message": "Payment completed successfully."
            }

        self.logger.warning("Payment failed | Record ID: %s", record_id)

        return {
            "success": False,
            "message": "Payment could not be completed."
        }

    def get_dashboard_data(self):
        stats = self.database.get_statistics()
        stats["capacity"] = self.capacity
        stats["available_spaces"] = self.capacity - stats["active_vehicles"]
        return stats

    def get_active_vehicles(self):
        return self.database.get_active_vehicles()

    def get_history(self):
        return self.database.get_history()
