import os
from pathlib import Path

# Определяем базовую директорию проекта (варианты в зависимости от расположения файла)
BASE_DIR = Path(__file__).parent.parent  # если config лежит в папке src
# BASE_DIR = Path(__file__).parent      # если config лежит в корне проекта

# Основные пути к файлам
file_path = BASE_DIR / "data" / "operations.xlsx"  # основной путь к файлу транзакций
file_path1 = BASE_DIR / "data" / "operations.xlsx"  # основной путь к файлу транзакций
log_path = BASE_DIR / "logs" / "app.log"  # путь к лог-файлу

# Создаем необходимые директории, если они не существуют
os.makedirs(BASE_DIR / "data", exist_ok=True)
os.makedirs(BASE_DIR / "logs", exist_ok=True)

# Настройки приложения
DEFAULT_SETTINGS = {
    "encoding": "utf-8",
    "date_format": "%Y-%m-%d",
    "datetime_format": "%Y-%m-%d %H:%M:%S",
}

# Категории для анализа
CATEGORIES = {
    "required": ["Еда", "Транспорт", "Развлечения", "Наличные"],
    "optional": ["Супермаркеты", "АЗС", "Рестораны", "Переводы"]
}

# Настройки кешбэка
CASHBACK = {
    "default_rate": 0.01,  # 1% базовый кешбэк
    "special_rates": {
        "Супермаркеты": 0.05,
        "АЗС": 0.03,
        "Рестораны": 0.07
    }
}

if __name__ == "__main__":
    # Проверка создания путей
    print(f"Путь к файлу транзакций: {file_path}")
    print(f"Путь к лог-файлу: {log_path}")
    print("Конфигурация успешно загружена")
