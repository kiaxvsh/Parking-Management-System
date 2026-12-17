
import unittest
import tempfile
import os

from utils.validator import (
    validate_plate,
    validate_name,
    validate_discount
)

from models.vehicle import Car, Motorcycle, Truck
from database.database import Database


class ParkingSystemTests(unittest.TestCase):

    def setUp(self):
        # Create a separate temporary database for every test
        self.temp_db = tempfile.NamedTemporaryFile(
            suffix=".db",
            delete=False
        )
        self.temp_db.close()

        self.database = Database(self.temp_db.name)

    def tearDown(self):
        if os.path.exists(self.temp_db.name):
            os.remove(self.temp_db.name)

    # Test 1: Plate validation
    def test_valid_plate(self):
        self.assertTrue(validate_plate("ABC-123"))
        self.assertFalse(validate_plate("A!"))

    # Test 2: Owner name validation
    def test_valid_name(self):
        self.assertTrue(validate_name("John Smith"))
        self.assertFalse(validate_name("J1"))

    # Test 3: Discount validation
    def test_valid_discount(self):
        self.assertTrue(validate_discount(20))
        self.assertTrue(validate_discount(0))
        self.assertFalse(validate_discount(120))

    # Test 4: Vehicle hourly rates
    def test_vehicle_rates(self):
        car = Car("CAR123", "John Smith", "Toyota", "Red")
        motorcycle = Motorcycle("MOT123", "John Smith", "Honda", "Black")
        truck = Truck("TRK123", "John Smith", "Volvo", "White")

        self.assertEqual(car.get_hourly_rate(), 5)
        self.assertEqual(motorcycle.get_hourly_rate(), 3)
        self.assertEqual(truck.get_hourly_rate(), 8)

    # Test 5: Register vehicle in database
    def test_add_vehicle(self):
        car = Car("TEST123", "John Smith", "Toyota", "Red")

        record_id = self.database.add_vehicle(car, 1)

        self.assertIsNotNone(record_id)

        active = self.database.find_active_vehicle("TEST123")

        self.assertIsNotNone(active)
        self.assertEqual(active["plate_number"], "TEST123")

    # Test 6: Prevent duplicate active vehicle
    def test_duplicate_vehicle(self):
        car = Car("TEST123", "John Smith", "Toyota", "Red")

        first = self.database.add_vehicle(car, 1)
        second = self.database.add_vehicle(car, 2)

        self.assertIsNotNone(first)
        self.assertIsNone(second)

    # Test 7: Close parking record
    def test_vehicle_exit(self):
        car = Car("TEST123", "John Smith", "Toyota", "Red")

        record_id = self.database.add_vehicle(car, 1)

        result = self.database.close_vehicle_record(
            record_id,
            10.0,
            0
        )

        self.assertTrue(result)

        active = self.database.find_active_vehicle("TEST123")

        self.assertIsNone(active)

    # Test 8: Complete payment
    def test_payment(self):
        car = Car("TEST123", "John Smith", "Toyota", "Red")

        record_id = self.database.add_vehicle(car, 1)

        self.database.close_vehicle_record(record_id, 10.0, 0)

        result = self.database.mark_as_paid(record_id)

        self.assertTrue(result)

        history = self.database.get_history()

        self.assertEqual(history[0]["is_paid"], 1)

    # Test 9: Dashboard statistics
    def test_statistics(self):
        car = Car("TEST123", "John Smith", "Toyota", "Red")

        self.database.add_vehicle(car, 1)

        stats = self.database.get_statistics()

        self.assertEqual(stats["active_vehicles"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
