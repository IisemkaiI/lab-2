import json
from pathlib import Path
from typing import Dict, Any

DEFAULT_DATA = {"categories": [], "transactions": []}

class JsonStorage:
    def __init__(self, path: str = "budget_data.json"):
        self.path = Path(path)

    def load(self) -> Dict[str, Any]:
        if not self.path.exists():
            return {"categories": [], "transactions": []}
        with self.path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        data.setdefault("categories", [])
        data.setdefault("transactions", [])
        return data

    def save(self, data: Dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
