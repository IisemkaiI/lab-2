import tempfile
from pathlib import Path
import pytest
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


def test_regression_duplicate_categories_are_forbidden():
    service = make_service()
    service.add_category("Еда", "expense")
    with pytest.raises(ValueError):
        service.add_category(" еда ", "expense")


def test_regression_negative_and_zero_amount_are_forbidden():
    service = make_service()
    category = service.add_category("Зарплата", "income")
    with pytest.raises(ValueError):
        service.add_transaction(0, category.id)
    with pytest.raises(ValueError):
        service.add_transaction(-10, category.id)


def test_regression_transaction_for_missing_category_is_forbidden():
    service = make_service()
    with pytest.raises(ValueError):
        service.add_transaction(100, 999)


def test_regression_report_by_category():
    service = make_service()
    salary = service.add_category("Зарплата", "income")
    food = service.add_category("Еда", "expense")
    service.add_transaction(2000, salary.id)
    service.add_transaction(300, food.id)
    assert service.report_by_category() == {"Зарплата": 2000.0, "Еда": -300.0}
