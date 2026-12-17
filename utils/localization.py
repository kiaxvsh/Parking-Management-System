
class Localization:
    TRANSLATIONS = {
        "en": {
            "title": "Parking Management System",
            "entry": "Vehicle Entry",
            "exit": "Vehicle Exit",
            "history": "History",
            "success": "Operation completed successfully",
            "error": "An error occurred",
            "payment": "Payment",
            "available": "Available Spaces"
        },

        "ru": {
            "title": "Система управления парковкой",
            "entry": "Въезд автомобиля",
            "exit": "Выезд автомобиля",
            "history": "История",
            "success": "Операция успешно завершена",
            "error": "Произошла ошибка",
            "payment": "Оплата",
            "available": "Свободные места"
        }
    }

    def __init__(self, language="en"):
        self.set_language(language)

    def set_language(self, language):
        if language not in self.TRANSLATIONS:
            raise ValueError("Unsupported language")

        self.language = language

    def get(self, key):
        return self.TRANSLATIONS[self.language].get(key, key)
