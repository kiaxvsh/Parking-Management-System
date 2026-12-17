
import json
import pickle
import xml.etree.ElementTree as ET
from pathlib import Path


class Serializer:
    """Exports and imports parking records in different formats."""

    def __init__(self):
        self.folder = Path("data")
        self.folder.mkdir(exist_ok=True)

    def save_json(self, records):
        path = self.folder / "parking_records.json"

        with path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)

        return path

    def load_json(self):
        path = self.folder / "parking_records.json"

        if not path.exists():
            return []

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def save_binary(self, records):
        path = self.folder / "parking_records.dat"

        with path.open("wb") as file:
            pickle.dump(records, file)

        return path

    def load_binary(self):
        path = self.folder / "parking_records.dat"

        if not path.exists():
            return []

        with path.open("rb") as file:
            return pickle.load(file)

    def save_xml(self, records):
        root = ET.Element("parking_records")

        for record in records:
            vehicle = ET.SubElement(root, "vehicle")

            for key, value in record.items():
                field = ET.SubElement(vehicle, key)
                field.text = "" if value is None else str(value)

        path = self.folder / "parking_records.xml"

        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")
        tree.write(path, encoding="utf-8", xml_declaration=True)

        return path
