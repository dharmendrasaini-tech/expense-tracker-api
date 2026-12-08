from app.schemas.expenses import ExpenseCreate, ExpenseModify, ExpenseResponse
from decimal import Decimal
import pytest
from pydantic import ValidationError



def test_expense_create_valid_data():

    #Arrange
    title = "Cinema ticket"
    amount = 450
    category = "Entertainment"


    #Act
    expense = ExpenseCreate(title=title, amount=amount, category=category)

    #Assert

    assert expense.title == title
    assert expense.amount == amount
    assert isinstance(expense.amount, Decimal)
    assert expense.category == category
    assert expense.notes is None


def test_expense_create_accepts_null_notes():

    #Arrange
    title = "Cinema ticket"
    amount = 500
    category = "Entertainment"


    #Act
    expense = ExpenseCreate(title=title, amount=amount, category=category, notes=None)

    #Assert 
    assert expense.notes is None



def test_expense_create_accepts_string_notes():

    #Arrange
    title = "Burger"
    amount = 450
    category = "Food"
    notes = "Very tasty"

    #Act
    expense = ExpenseCreate(title=title, amount=amount, category=category, notes=notes)

    #Assert
    assert isinstance(expense.notes, str)
    assert expense.notes == notes


@pytest.mark.parametrize("title", ["  ","",123, None ])
def test_expense_create_rejects_invalid_title(title):

    #Arrange
    amount = 450
    category = "Entertainment"

    #Act and Assert
    with pytest.raises(ValidationError):
        ExpenseCreate(title=title, amount=amount, category=category)


def test_expense_create_rejects_omitted_title():

    #Arrange
  
    amount = 500
    category = "Entertainment"

    #Act and Assert

    with pytest.raises(ValidationError):
        ExpenseCreate(amount=amount, category=category)
 


def test_expense_create_normalises_title():

    # Arrange

    title = "    Burger  "
    amount = 450
    category = "Food"

    # Act

    expense = ExpenseCreate(title=title, amount=amount, category=category)

    # Assert
    assert expense.title == "Burger"

@pytest.mark.parametrize("amount", [None, "abc", -234, 0, 12.123])
def test_expense_create_rejects_invalid_amount(amount):

    #Arrange
    title = "fruits"    
    category = "Food"

    with pytest.raises(ValidationError):
        ExpenseCreate(title=title,amount=amount,category=category)


def test_expense_create_rejects_omitted_amount():

    #Arrange
    title = "mango"
    category = "Food"

    #Act and Assert
    with pytest.raises(ValidationError):
        ExpenseCreate(title=title,category=category)


@pytest.mark.parametrize("amount", [0.01, 1.0, 1.1 , 12.22])
def test_expense_create_accepts_fractional_amount(amount):

    #Arrange
    title = "mango"
    category = "Food"

    #Act
    expense = ExpenseCreate(title=title,amount=amount, category=category)

    #Assert 
    assert expense.amount == Decimal(str(amount))


@pytest.mark.parametrize("category", [None, 123, 123.23, "routers"])
def test_expense_create_rejects_invalid_category(category):

    #Arrange
    title = "mango"
    amount = 12

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseCreate(title=title, amount=amount, category=category)



def test_expense_create_rejects_omitted_category():

    #Arrange
    title = "mango"
    amount = 345

    #Act and Assert
    with pytest.raises(ValidationError):
        ExpenseCreate(title=title, amount=amount)


@pytest.mark.parametrize("notes", [123, 23.45])
def test_expense_create_rejects_invalid_notes(notes):

    #Arrange
    title = "mango"
    amount = 34
    category = "Food"

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseCreate(title=title, amount=amount, category=category, notes=notes)




# Expense Modify schema tests

def test_expense_modify_valid_data():

    #Arrange
    title = "mango"
    amount = 50
    category = "Food"
    notes = "tasty"

    #Act
    modify_expense = ExpenseModify(title=title,amount=amount,category=category,notes=notes)

    #Assert
    assert modify_expense.title == title
    assert modify_expense.amount == amount
    assert type(modify_expense.amount) == Decimal
    assert modify_expense.category == category
    assert modify_expense.notes == notes


def test_expense_modify_accepts_partial_data():

    #Arrange
    title = "mango"
    expected = {"title": title}

    #Act
    modified_expense = ExpenseModify(title=title)

    actual_modified_expense = modified_expense.model_dump(exclude_unset=True)

    #Assert
    assert actual_modified_expense == expected

def test_expense_modify_with_omitted_fields():

    #Arrange
    expected = {}

    #Act and assert
    modified_expense = ExpenseModify()

    assert modified_expense.model_dump(exclude_unset=True) == expected


def test_expense_modify_null_supplied_notes():

    #Arrange
    
    expected = {"notes": None}

    #Act and assert
    modified_expense = ExpenseModify(notes = None)

    assert modified_expense.model_dump(exclude_unset=True) == expected


@pytest.mark.parametrize("field", ["title", "amount", "category"])
def test_expense_modify_rejects_null_fields(field):

    #Arrange
    data = {"title": "mango", "amount": 50, "category": "Food"}
    data[field] = None

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseModify(**data)


@pytest.mark.parametrize("title", ["", "  ", 123])
def test_expense_modify_rejects_invalid_title(title):


    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseModify(title=title)


@pytest.mark.parametrize("amount", [-12, 12.2345, 0, "tasty"])
def test_expense_modify_rejects_invalid_amount(amount):

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseModify(amount=amount)

    
@pytest.mark.parametrize("amount", [0.1, 1.0, 1.11])
def test_expense_modify_accepts_fractional_amount(amount):

    modified_expense = ExpenseModify(amount=amount)

    assert type(modified_expense.amount) == Decimal
    assert modified_expense.amount == Decimal(str(amount))

@pytest.mark.parametrize("category", [123, 12.23, "tasty"])
def test_expense_modify_rejects_invalid_category(category):

    with pytest.raises(ValidationError):
        ExpenseModify(category=category)

@pytest.mark.parametrize("notes", [123, 12.123])
def test_expense_modify_rejects_invalid_notes(notes):

    with pytest.raises(ValidationError):
        ExpenseModify(notes=notes)


def test_expense_modify_normalizes_title():

    title = "  mango  "
    expected = {"title": "mango"}

    modified_title = ExpenseModify(title=title)

    assert modified_title.model_dump(exclude_unset=True) == expected


# Response model schema tests

def test_expense_response_valid_data():

    #Arrange
    expense_id = 1
    title = "mango"
    amount = 50
    category = "Food"

    #Act
    response = ExpenseResponse(expense_id=expense_id, title=title, amount=amount, category=category)

    #Assert
    assert response.expense_id == expense_id
    assert response.title == title
    assert response.amount == amount
    assert type(response.amount) == Decimal
    assert response.category == category
    assert response.notes is None

@pytest.mark.parametrize("field", ["expense_id", "title", "amount", "category"])
def test_expense_response_rejects_missing_fields(field):

    #Arrange
    data = {"expense_id": 1, "title": "mango", "amount": 50, "category": "Food"}

    del data[field]

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseResponse(**data)


@pytest.mark.parametrize("field",["expense_id", "title", "amount", "category"])   
def test_expense_response_rejects_null_fields(field):

    #Arrange
    data = {"expense_id": 1, "title": "mango", "amount": 50, "category": "Food"}

    data[field] = None

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseResponse(**data)


def test_expense_response_accepts_null_notes():

    #Arrange

    expense_id = 1
    title = "mango"
    amount = 50
    category = "Food"

    #Act
    response = ExpenseResponse(expense_id=expense_id, title=title, amount=amount, category=category, notes = None)

    #Assert 
    assert response.notes is None



def test_expense_response_rejects_empty_title():

    #Arrange
    expense_id = 1
    title = ""
    amount = 50
    category = "Food"

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseResponse(expense_id=expense_id, title=title, amount=amount, category=category)


@pytest.mark.parametrize("amount", [0,-123, 1.12234])
def test_expense_response_rejects_invalid_amount(amount):

    #Arrange
    expense_id = 1
    title = "mango"
    category = "Food"

    #Act and assert
    with pytest.raises(ValidationError):

        ExpenseResponse(expense_id=expense_id, title=title, amount=amount, category=category)



def test_expense_response_rejects_invalid_category():

    #Arrange

    expense_id = 1
    title = "mango"
    amount = 50
    category = "tasty"

    #Act and assert
    with pytest.raises(ValidationError):
        ExpenseResponse(expense_id=expense_id, title=title, amount=amount, category=category)



def test_expense_response_serialization():

    #Arrange

    expense_id = 1
    title = "mango"
    amount = Decimal("50")
    category = "Food"

    expected = {
        "expense_id": 1,
        "title": "mango",
        "amount": "50",
        "category": "Food",
        "notes": None
        }

    #Act
    response = ExpenseResponse(expense_id=expense_id,title=title,amount=amount,category=category)
    actual = response.model_dump(mode="json")

    #Assert
    assert actual == expected







