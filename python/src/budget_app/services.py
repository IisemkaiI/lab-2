from .models import Category, Transaction
from .validation import validate_category_name, validate_category_type, validate_amount

class BudgetService:
    def __init__(self, storage):
        self.storage = storage
        self.data = self.storage.load()

    def _next_id(self, collection_name: str) -> int:
        collection = self.data[collection_name]
        return max([item["id"] for item in collection], default=0) + 1

    def add_category(self, name: str, type_: str) -> Category:
        validate_category_name(name)
        validate_category_type(type_)
        normalized = name.strip()
        for category in self.data["categories"]:
            if category["name"].lower() == normalized.lower() and category["type"] == type_:
                raise ValueError("Категория уже существует")
        category = Category(id=self._next_id("categories"), name=normalized, type=type_)
        self.data["categories"].append(category.to_dict())
        self.storage.save(self.data)
        return category

    def list_categories(self):
        return list(self.data["categories"])

    def add_transaction(self, amount: float, category_id: int, comment: str = "") -> Transaction:
        validate_amount(amount)
        category = self.get_category(category_id)
        if not category:
            raise ValueError("Категория не найдена")
        transaction = Transaction(
            id=self._next_id("transactions"),
            amount=round(float(amount), 2),
            category_id=int(category_id),
            comment=str(comment)[:100],
            created_at=Transaction.now_iso(),
        )
        self.data["transactions"].append(transaction.to_dict())
        self.storage.save(self.data)
        return transaction

    def get_category(self, category_id: int):
        for category in self.data["categories"]:
            if category["id"] == int(category_id):
                return category
        return None

    def list_transactions(self):
        return list(self.data["transactions"])

    def balance(self) -> float:
        result = 0.0
        for transaction in self.data["transactions"]:
            category = self.get_category(transaction["category_id"])
            if not category:
                continue
            if category["type"] == "income":
                result += float(transaction["amount"])
            else:
                result -= float(transaction["amount"])
        return round(result, 2)

    def report_by_category(self):
        report = {}
        for transaction in self.data["transactions"]:
            category = self.get_category(transaction["category_id"])
            if not category:
                continue
            key = category["name"]
            sign = 1 if category["type"] == "income" else -1
            report[key] = round(report.get(key, 0.0) + sign * float(transaction["amount"]), 2)
        return report
