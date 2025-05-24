import json
import os
import pandas as pd
from config import file_path, file_path1
from src.utils import get_currency_rates, get_data_range, get_stock_prices, group_expenses, group_income


def analyze_data(date_str, data_range="M"):
    """Главная функция для анализа данных."""
    start_date, end_date = get_data_range(date_str, data_range)

    try:
        # Чтение данных и преобразование дат
        filtered_data = pd.read_excel(file_path)

        # Убедимся, что даты преобразованы в datetime
        filtered_data["Дата операции"] = pd.to_datetime(
            filtered_data["Дата операции"],
            format="%d.%m.%Y %H:%M:%S",
            errors="coerce"  # Некорректные даты станут NaT
        )

        # Удаляем строки с некорректными датами
        filtered_data = filtered_data.dropna(subset=["Дата операции"])

        # Фильтруем данные по дате (теперь сравнение работает)
        filtered_data = filtered_data[
            (filtered_data["Дата операции"] >= start_date) &
            (filtered_data["Дата операции"] <= end_date)
            ]

    except Exception as e:
        raise ValueError(f"Ошибка при обработке данных: {e}")

    # Анализ расходов
    expenses_summary = group_expenses(filtered_data)
    total_expenses = filtered_data["Сумма операции"].sum()

    # Анализ поступлений
    income_summary = group_income(filtered_data)
    total_income = filtered_data["Сумма операции"][filtered_data["Сумма операции"] > 0].sum()

    # Работа с настройками пользователя
    settings_path = os.path.join(os.path.dirname(__file__), "user_settings.json")

    if not os.path.exists(settings_path):
        default_settings = {
            "user_currencies": ["USD", "EUR"],
            "user_stocks": ["GAZP", "SBER"]
        }
        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(default_settings, f, ensure_ascii=False, indent=4)
        user_settings = default_settings
    else:
        try:
            with open(settings_path, "r", encoding="utf-8") as f:
                user_settings = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Ошибка в формате файла настроек: {e}")

    # Получение валютных курсов и цен акций
    currency_rates = get_currency_rates(user_settings["user_currencies"])
    stock_prices = get_stock_prices(user_settings["user_stocks"])

    # Формирование итогового ответа
    result = {
        "Расходы": {"Общая сумма": total_expenses, "Основные": expenses_summary.to_dict(orient="records")},
        "Поступления": {"Общая сумма": total_income, "Основные": income_summary.to_dict(orient="records")},
        "Курс валют": currency_rates,
        "Цены акций": stock_prices,
    }
    return result


if __name__ == "__main__":
    result = analyze_data(date_str="31.12.2021 16:44:00", data_range="M")
    print(json.dumps(result, ensure_ascii=False, indent=4))