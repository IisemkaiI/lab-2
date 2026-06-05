def validate_category_name(name: str) -> None:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Название категории не должно быть пустым")
    if len(name.strip()) > 50:
        raise ValueError("Название категории должно содержать не более 50 символов")


def validate_category_type(type_: str) -> None:
    if type_ not in {"income", "expense"}:
        raise ValueError("Тип категории должен быть 'income' или 'expense'")


def validate_amount(amount: float) -> None:
    try:
        value = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Сумма должна быть числом")
    if value <= 0:
        raise ValueError("Сумма должна быть больше нуля")
    if value > 1_000_000_000:
        raise ValueError("Сумма слишком большая")
