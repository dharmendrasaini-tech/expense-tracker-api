from fastapi import APIRouter, HTTPException 
from typing import Literal
from app.schemas.expenses import ExpenseCreate, ExpenseResponse, ExpenseModify
from app.repositories.expenses import create_expense,get_all_expenses, get_expense_by_id, modify_expense, delete_expense, filter_expense_by_category, calculate_total_expenditure, calculate_total_expenditure_by_category


router = APIRouter(prefix="/expenses", tags=["Expenses"])

@router.post("", response_model=ExpenseResponse, status_code= 201)
def create_expense_endpoint(expense_data: ExpenseCreate):

    expense = create_expense(expense_data)

    return expense


@router.get("", response_model= list[ExpenseResponse])
def get_expenses_endpoint(category: Literal["Food", "Groceries", "Transportation", "Healthcare", "Shopping", "Utilities", "Entertainment", "Other"] | None=None):

    if category is None:
        return get_all_expenses()

    return filter_expense_by_category(category)


@router.get("/summary")
def get_expenses_summary_endpoint(category: Literal["Food", "Groceries", "Transportation", "Healthcare", "Shopping", "Utilities", "Entertainment", "Other"]| None=None):

    if category is None:
        total = calculate_total_expenditure()
    else:
        total = calculate_total_expenditure_by_category(category)

    return {"total_value": total}


@router.get("/{expense_id}", response_model=ExpenseResponse)
def get_expense_by_id_endpoint(expense_id: int):


    expense = get_expense_by_id(expense_id)

    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found.")

    return expense


@router.patch("/{expense_id}", response_model=ExpenseResponse)
def modify_expense_endpoint(expense_id: int, modify_exp_data: ExpenseModify):

    modified_exp = modify_expense(expense_id,modify_exp_data)

    if modified_exp is None:
        raise HTTPException(status_code=404, detail="Expense not found.")

    return modified_exp


@router.delete("/{expense_id}", status_code=204)
def delete_expense_endpoint(expense_id: int):

    result = delete_expense(expense_id)

    if result is False:
        raise HTTPException(status_code=404, detail="Expense not found.")





