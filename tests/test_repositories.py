import pytest
from app.schemas.expenses import ExpenseCreate, ExpenseModify
from app.repositories.expenses import create_expense, get_all_expenses, get_expense_by_id, modify_expense, delete_expense, filter_expense_by_category, calculate_total_expenditure, calculate_total_expenditure_by_category
from decimal import Decimal

from app.repositories import expenses

@pytest.fixture(autouse=True)
def reset_expenses():
    expenses._expenses.clear()
    expenses._next_expense_id = 1


def test_create_expense_success():

    #Arrange
    title = "mango"
    amount = 450
    category = "Food"

    expected_expense = {"expense_id": 1, "title": title, "amount": amount, "category": category, "notes": None}

    expense_data = ExpenseCreate(title=title, amount=amount, category=category)

    #Act
    expense = create_expense(expense_data)

    #Assert
    assert expense == expected_expense

    assert type(expense["amount"]) == Decimal

    assert expenses._expenses == {1: {"expense_id": 1, "title": title, "amount": amount, "category": category, "notes": None}}




def test_create_expense_generates_unique_ids():

    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    expected_expense_1 = {"expense_id": 1, "title": "mango", "amount": 400, "category": "Food", "notes": None}

    expected_expense_2 = {"expense_id": 2, "title": "movie", "amount": 500, "category": "Entertainment", "notes": None}

    
    expense1_data = ExpenseCreate(**payload1)
    expense2_data = ExpenseCreate(**payload2)

    expense1 = create_expense(expense1_data)
    expense2 = create_expense(expense2_data)

    assert expense1 == expected_expense_1
    assert expense2 == expected_expense_2

    assert expenses._expenses == {
        1: expected_expense_1,
        2: expected_expense_2
    }



def test_create_expense_prevents_external_mutation():


    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    expense = create_expense(expense_data)

    expense["title"] = "apple"

    assert expenses._expenses[1]["title"] == "mango"



def test_get_all_expenses_success():

    #Arrange

    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    expected_expense_1 = {"expense_id": 1, "title": "mango", "amount": 400, "category": "Food", "notes": None}

    expected_expense_2 = {"expense_id": 2, "title": "movie", "amount": 500, "category": "Entertainment", "notes": None}
    

    expense1_data = ExpenseCreate(**payload1)
    expense2_data = ExpenseCreate(**payload2)

    create_expense(expense1_data)
    create_expense(expense2_data)


    result = get_all_expenses()

    assert result == [expected_expense_1, expected_expense_2]



def test_get_all_expenses_returns_empty_list_when_no_expenses():

    result = get_all_expenses()

    assert result == []


def test_get_all_expenses_prevents_external_mutation():

    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    result = get_all_expenses()

    result[0]["title"] = "apple"

    assert expenses._expenses[1]["title"] == "mango"



def test_get_expense_by_id():

    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}
    expense_id1 = 1
    expense_id2 = 2

    expected_expense_1 = {"expense_id": 1, "title": "mango", "amount": 400, "category": "Food", "notes": None}

    expected_expense_2 = {"expense_id": 2, "title": "movie", "amount": 500, "category": "Entertainment", "notes": None}

    expense1_data = ExpenseCreate(**payload1)
    expense2_data = ExpenseCreate(**payload2)

    create_expense(expense1_data)
    create_expense(expense2_data)

    assert get_expense_by_id(expense_id1) == expected_expense_1
    assert get_expense_by_id(expense_id2) == expected_expense_2


def test_get_expense_by_id_returns_none_when_not_found():

    expense_id = 999

    assert get_expense_by_id(expense_id) is None


def test_get_expense_by_id_prevents_external_mutation():


    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    expense_id = expenses._expenses[1]["expense_id"]

    result = get_expense_by_id(expense_id)

    result["title"] = "apple"

    assert expenses._expenses[1]["title"] == "mango"


def test_modify_expense_success():

    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    expense_id = expenses._expenses[1]["expense_id"]


    modify_data = ExpenseModify(title = "apple")

    modified_expense = modify_expense(expense_id, modify_data)

    assert expenses._expenses[1]["title"] == "apple"

    assert modified_expense == {"expense_id": 1, "title": "apple", "amount": 400, "category": "Food", "notes": None}


def test_modify_expense_missing_expense():

    expense_id = 999

    modify_data = ExpenseModify(title="apple")

    modified_exp_result = modify_expense(expense_id, modify_data)

    assert modified_exp_result is None


def test_modify_expense_accepts_none_notes():

    payload = {"title": "mango", "amount": 400, "category": "Food", "notes": "tasty"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    expense_id = expenses._expenses[1]["expense_id"]

    modify_data = ExpenseModify(notes=None)


    modified_exp_result = modify_expense(expense_id, modify_data)

    assert modified_exp_result["notes"] is None




def test_modify_expense_prevents_external_mutation():


    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    expense_id = expenses._expenses[1]["expense_id"]

    modify_data = ExpenseModify(title= "apple")

    modified_exp_result = modify_expense(expense_id,modify_data)

    modified_exp_result["title"] = "banana"

    assert expenses._expenses[expense_id]["title"] == "apple"


def test_delete_expense_success():



    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expense_data = ExpenseCreate(**payload)

    create_expense(expense_data)

    expense_id = expenses._expenses[1]["expense_id"]

    deleted_exp_result = delete_expense(expense_id)

    assert deleted_exp_result is True

    assert expenses._expenses == {}


def test_delete_expense_returns_false_when_not_found():

    expense_id = 999

    delete_exp_result = delete_expense(expense_id)

    assert delete_exp_result is False




def test_filter_expense_by_category_success():


    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    expected_expense_1 = {"expense_id": 1, "title": "mango", "amount": 400, "category": "Food", "notes": None}

    expected_expense_2 = {"expense_id": 2, "title": "movie", "amount": 500, "category": "Entertainment", "notes": None}

    expense1_data = ExpenseCreate(**payload1)
    expense2_data = ExpenseCreate(**payload2)

    create_expense(expense1_data)
    create_expense(expense2_data)

    assert filter_expense_by_category("Food") == [expected_expense_1]
    assert filter_expense_by_category("Entertainment") == [expected_expense_2]


def test_calculate_total_expenditure():

    expense1 = ExpenseCreate(title="mango", amount="400.50", category="Food")
    expense2 = ExpenseCreate(title="movie", amount="500.25", category="Entertainment")


    create_expense(expense1)
    create_expense(expense2)

    result = calculate_total_expenditure()

    assert result == Decimal("900.75")
    assert isinstance(result, Decimal)




def test_calculate_total_expenditure_by_category():

    expense1 = ExpenseCreate(
        title="mango", amount=400, category="Food"
    )

    expense2 = ExpenseCreate(
        title="movie", amount=500, category="Entertainment"
    )

    expense3 = ExpenseCreate(
        title="apple", amount=200, category="Food"
    )

    create_expense(expense1)
    create_expense(expense2)
    create_expense(expense3)

    result = calculate_total_expenditure_by_category("Food")

    assert result == Decimal("600")
    assert isinstance(result, Decimal)
















    































    
