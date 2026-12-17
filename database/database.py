
import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager


class Database:
    """Handles all database operations for the parking system."""

    def __init__(self, database_name="parking.db"):
        self.database_path = Path(database_name)

        if not self.database_path.is_absolute():
            self.database_path = (
                Path(__file__).resolve().parent.parent / self.database_path
            )

        self.create_tables()

    @contextmanager
    def connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def create_tables(self):
        with self.connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS parking_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    plate_number TEXT NOT NULL,
                    owner_name TEXT NOT NULL,
                    brand TEXT NOT NULL,
                    vehicle_color TEXT NOT NULL,
                    vehicle_type TEXT NOT NULL,
                    spot_number INTEGER NOT NULL,
                    entry_time TEXT NOT NULL,
                    exit_time TEXT,
                    total_cost REAL DEFAULT 0,
                    discount REAL DEFAULT 0,
                    is_paid INTEGER DEFAULT 0
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_plate_number
                ON parking_records(plate_number)
            """)

    def add_vehicle(self, vehicle, spot_number):
        with self.connect() as connection:
            active = connection.execute("""
                SELECT id FROM parking_records
                WHERE plate_number = ? AND exit_time IS NULL
            """, (vehicle.plate_number,)).fetchone()

            if active:
                return None

            cursor = connection.execute("""
                INSERT INTO parking_records (
                    plate_number, owner_name, brand, vehicle_color,
                    vehicle_type, spot_number, entry_time
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                vehicle.plate_number,
                vehicle.owner_name,
                vehicle.brand,
                vehicle.color,
                vehicle.vehicle_type,
                spot_number,
                datetime.now().isoformat(timespec="seconds")
            ))

            return cursor.lastrowid

    def get_active_vehicles(self):
        with self.connect() as connection:
            rows = connection.execute("""
                SELECT * FROM parking_records
                WHERE exit_time IS NULL
                ORDER BY entry_time DESC
            """).fetchall()

            return [dict(row) for row in rows]

    def find_active_vehicle(self, plate_number):
        with self.connect() as connection:
            row = connection.execute("""
                SELECT * FROM parking_records
                WHERE plate_number = ? AND exit_time IS NULL
                ORDER BY id DESC LIMIT 1
            """, (plate_number,)).fetchone()

            return dict(row) if row else None

    def close_vehicle_record(self, record_id, total_cost, discount=0):
        with self.connect() as connection:
            cursor = connection.execute("""
                UPDATE parking_records
                SET exit_time = ?, total_cost = ?, discount = ?
                WHERE id = ? AND exit_time IS NULL
            """, (
                datetime.now().isoformat(timespec="seconds"),
                total_cost,
                discount,
                record_id
            ))

            return cursor.rowcount > 0

    def mark_as_paid(self, record_id):
        with self.connect() as connection:
            cursor = connection.execute("""
                UPDATE parking_records
                SET is_paid = 1
                WHERE id = ? AND exit_time IS NOT NULL
            """, (record_id,))

            return cursor.rowcount > 0

    def get_history(self):
        with self.connect() as connection:
            rows = connection.execute("""
                SELECT * FROM parking_records
                ORDER BY id DESC
            """).fetchall()

            return [dict(row) for row in rows]

    def get_statistics(self):
        with self.connect() as connection:
            active = connection.execute("""
                SELECT COUNT(*) FROM parking_records
                WHERE exit_time IS NULL
            """).fetchone()[0]

            revenue = connection.execute("""
                SELECT COALESCE(SUM(total_cost), 0)
                FROM parking_records
                WHERE is_paid = 1
            """).fetchone()[0]

            unpaid = connection.execute("""
                SELECT COALESCE(SUM(total_cost), 0)
                FROM parking_records
                WHERE exit_time IS NOT NULL AND is_paid = 0
            """).fetchone()[0]

            return {
                "active_vehicles": active,
                "revenue": round(revenue, 2),
                "unpaid_amount": round(unpaid, 2)
            }
