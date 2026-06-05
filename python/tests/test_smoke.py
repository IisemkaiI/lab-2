import tempfile
from pathlib import Path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.budget_app.storage import JsonStorage
from src.budget_app.services import BudgetService


def make_service():
    temp = tempfile.TemporaryDirectory()
    path = Path(temp.name) / "data.json"
    service = BudgetService(JsonStorage(str(path)))
    service._tempdir = temp
    return service


def test_smoke_add_category_and_transaction_and_balance():
    service = make_service()
    salary = service.add_category("Зарплата", "income")
    food = service.add_category("Еда", "expense")
    service.add_transaction(1000, salary.id, "ежемесячная зарплата")
    service.add_transaction(150.25, food.id, "обед")
    assert service.balance() == 849.75


def test_smoke_lists_are_available():
    service = make_service()
    assert service.list_categories() == []
    assert service.list_transactions() == []
