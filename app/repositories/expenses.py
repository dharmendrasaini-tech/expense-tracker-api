from app.schemas.expenses import ExpenseCreate, ExpenseModify
from decimal import Decimal

_expenses = {}
_next_expense_id = 1


def create_expense(expense_data: ExpenseCreate) ->dict:

    global _next_expense_id

    expense = {
        "expense_id": _next_expense_id,
        "title": expense_data.title,
        "amount": expense_data.amount,
        "category": expense_data.category,
        "notes": expense_data.notes

    }

    _expenses[_next_expense_id] = expense

    _next_expense_id += 1

    return expense.copy()



def get_all_expenses() -> list[dict]:

    result = []

    for expense in _expenses.values():
        result.append(expense.copy())


    return result


def get_expense_by_id(expense_id: int) -> dict | None:

    if expense_id not in _expenses:
        return None

    expense = _expenses[expense_id].copy()

    return expense


def modify_expense(expense_id: int, expense_data: ExpenseModify) -> dict | None:

    if expense_id not in _expenses:
        return None

    update_data = expense_data.model_dump(exclude_unset=True)

    _expenses[expense_id].update(update_data)

    updated_expense = _expenses[expense_id].copy()

    return updated_expense


def delete_expense(expense_id: int) -> bool:

    if expense_id not in _expenses:
        return False

    del _expenses[expense_id]

    return True


def filter_expense_by_category(category: str) -> list[dict]:

    result = []

    for expense in _expenses.values():
        if expense["category"] == category:
            result.append(expense.copy())

    return result
    


def calculate_total_expenditure() -> Decimal:

    total = Decimal("0")

    for expense in _expenses.values():
        total += expense["amount"]

    return total



def calculate_total_expenditure_by_category(category: str) -> Decimal:

    total = Decimal("0")

    for expense in _expenses.values():
        if expense["category"] == category:
            total += expense["amount"]

    return total











