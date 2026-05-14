import json

class BankingError(Exception):
    """Базове виключення для банківської системи."""
    def __init__(self, message: str, error_code: int):
        super().__init__(message)
        self.error_code = error_code

class ValidationError(BankingError):
    """Помилка валідації даних (наприклад, некоректний формат рахунку)."""
    def __str__(self):
        return f"[Код {self.error_code}] Помилка валідації: {self.args[0]}"

class InsufficientFundsError(BankingError):
    """Помилка при спробі зняти більше грошей, ніж є на рахунку."""
    def __init__(self, message, error_code, balance):
        super().__init__(message, error_code)
        self.balance = balance

    def __str__(self):
        return f"[Код {self.error_code}] Недостатньо коштів. Поточний баланс: {self.balance}"


def process_transaction(data_json: str):
    """Сценарій try/except/else/finally."""
    print(f"\n>>> Обробка транзакції: {data_json}")
    try:
        data = json.loads(data_json)
        amount = float(data["amount"])
        if amount <= 0:
            raise ValidationError("Сума має бути додатною", 400)
    except json.JSONDecodeError as e:
        raise ValidationError("Некоректний формат JSON", 401) from e
    except (KeyError, TypeError, ValueError) as e:
        print(f"Помилка в структурі даних: {type(e).__name__}")
    else:
        print(f"Успішно: Сума {amount} готова до відправки.")
    finally:
        print("Завершення операції (очищення ресурсів).")

def read_config_safe(filename: str):
    """Демонстрація контекстного менеджера (with)."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено.")
        raise
