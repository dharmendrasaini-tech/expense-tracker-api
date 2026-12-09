from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.repositories import expenses

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_expenses():
    expenses._expenses.clear()
    expenses._next_expense_id = 1


def test_create_expense_success():

    #Arrange
    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expected_expense = {"expense_id": 1, "title": "mango", "amount": "400", "category": "Food", "notes": None}

    #Act

    response = client.post("/expenses", json=payload)

    #Assert
    assert response.status_code == 201
    assert response.json() == expected_expense


def test_get_all_expense_success():

    #Arrange
    payload = {"title": "mango", "amount": 400, "category": "Food"}

    expected_expense = {"expense_id": 1, "title": "mango", "amount": "400", "category": "Food", "notes": None}

 
    response = client.post("/expenses", json=payload)

    assert response.status_code == 201

    #Act

    get_response = client.get("/expenses")

    assert get_response.status_code == 200
    assert get_response.json() == [expected_expense]

    

def test_get_expense_by_id():

    #Arrange
    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    expected_expense1 = {"expense_id": 1, "title": "mango", "amount": "400", "category": "Food", "notes": None}

    expected_expense2 = {"expense_id": 2, "title": "movie", "amount": "500", "category": "Entertainment", "notes": None}

 
    response1 = client.post("/expenses", json=payload1)
    response2 = client.post("/expenses", json=payload2)

    assert response1.status_code == 201
    assert response2.status_code == 201

    expense_id1 = 1
    expense_id2 = 2

    #Act

    get_response1 = client.get(f"/expenses/{expense_id1}")

    get_response2 = client.get(f"/expenses/{expense_id2}")

    #Assert
    assert get_response1.status_code == 200
    assert get_response2.status_code == 200

    assert get_response1.json() == expected_expense1
    assert get_response2.json() == expected_expense2



def test_modify_expense_success():

    #Arrange
    payload = {"title": "mango", "amount": 400, "category": "Food"}

 
    response = client.post("/expenses", json=payload)

    assert response.status_code == 201

    expense_id = 1

    expected_modify_expense = {"expense_id": 1, "title": "apple", "amount": "400", "category": "Food", "notes": None}

    modify_payload = {"title": "apple"}

    #Act

    modify_response = client.patch(f"/expenses/{expense_id}", json=modify_payload)

    #Assert

    assert modify_response.status_code == 200
    assert modify_response.json() == expected_modify_expense


def test_delete_expense_success():

    #Arrange
    payload = {"title": "mango", "amount": 400, "category": "Food"}


 
    response = client.post("/expenses", json=payload)

    assert response.status_code == 201

    expense_id = 1

    #Act

    delete_response = client.delete(f"/expenses/{expense_id}")

    #Assert

    assert delete_response.status_code == 204
    assert delete_response.content == b""

    get_response = client.get(f"/expenses/{expense_id}")

    assert get_response.status_code == 404
    



def test_filter_expenses_by_category_success():
    # Arrange
    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    expected_expense = {
        "expense_id": 1,
        "title": "mango",
        "amount": "400",
        "category": "Food",
        "notes": None
    }

    response1 = client.post("/expenses", json=payload1)
    response2 = client.post("/expenses", json=payload2)

    assert response1.status_code == 201
    assert response2.status_code == 201

    #Act

    filter_response = client.get("/expenses", params={"category": "Food"})

    #Assert

    assert filter_response.status_code == 200
    assert filter_response.json() == [expected_expense]



def test_get_expenses_summary_success():

    # Arrange
    payload1 = {"title": "mango", "amount": 400, "category": "Food"}
    payload2 = {"title": "apple", "amount": 200, "category": "Food"}
    payload3 = {"title": "movie", "amount": 500, "category": "Entertainment"}

    assert client.post("/expenses", json=payload1).status_code == 201
    assert client.post("/expenses", json=payload2).status_code == 201
    assert client.post("/expenses", json=payload3).status_code == 201

    # Act
    total_response = client.get("/expenses/summary")

    category_response = client.get(
        "/expenses/summary", params={"category": "Food"}
    )

    # Assert
    assert total_response.status_code == 200
    assert total_response.json() == {"total_value": 1100}

    assert category_response.status_code == 200
    assert category_response.json() == {"total_value": 600}




def test_expense_http_error_handling():

    # Arrange
    invalid_payload = {
        "title": "mango",
        "amount": -400,
        "category": "Food"
    }

    nonexistent_id = 999

    # Act
    create_response = client.post("/expenses", json=invalid_payload)

    get_response = client.get(f"/expenses/{nonexistent_id}")

    modify_response = client.patch(
        f"/expenses/{nonexistent_id}", json={"title": "apple"}
    )

    delete_response = client.delete(f"/expenses/{nonexistent_id}")

    # Assert
    assert create_response.status_code == 422
    assert get_response.status_code == 404
    assert modify_response.status_code == 404
    assert delete_response.status_code == 404







