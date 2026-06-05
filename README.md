.

## Состав архива
- `src/budget_app/` — многомодульная программа на Python «Budget App».
- `tests/` — автоматизированные дымовые и регрессионные тесты.
- `docs/` — готовые отчеты, тест-план, стратегия, тест-кейсы, баг-репорты и итоговый отчет.
- `docs/docx/` — те же документы в формате Word `.docx`.

## Запуск приложения
```bash
python main.py
```

## Запуск тестов
```bash
pip install -r requirements.txt
pytest -v
```

## Создание исполняемого файла
```bash
pyinstaller --onefile --name BudgetApp main.py
