from .storage import JsonStorage
from .services import BudgetService

MENU = """
Приложение учета бюджета
1. Добавить категорию дохода
2. Добавить категорию расхода
3. Добавить операцию
4. Показать категории
5. Показать операции
6. Показать баланс
0. Выход
"""

def run_cli(storage_path="budget_data.json"):
    service = BudgetService(JsonStorage(storage_path))
    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()
        try:
            if choice == "1":
                name = input("Название категории: ")
                print(service.add_category(name, "income"))
            elif choice == "2":
                name = input("Название категории: ")
                print(service.add_category(name, "expense"))
            elif choice == "3":
                amount = float(input("Сумма: "))
                category_id = int(input("ID категории: "))
                comment = input("Комментарий: ")
                print(service.add_transaction(amount, category_id, comment))
            elif choice == "4":
                print(service.list_categories())
            elif choice == "5":
                print(service.list_transactions())
            elif choice == "6":
                print("Баланс:", service.balance())
            elif choice == "0":
                break
            else:
                print("Неизвестное действие")
        except Exception as exc:
            print("Ошибка:", exc)
