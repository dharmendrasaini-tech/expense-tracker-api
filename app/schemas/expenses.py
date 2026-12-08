from pydantic import BaseModel, StringConstraints, Field, field_validator
from typing import Annotated, Literal 
from decimal import Decimal

class ExpenseCreate(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    amount: Decimal = Field(gt=0, decimal_places=2)
    category: Literal["Food", "Groceries", "Transportation", "Healthcare", "Shopping", "Utilities", "Entertainment", "Other"]
    notes: str | None = None



class ExpenseModify(BaseModel):

    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)] | None=None
    amount :Decimal | None = Field(default=None, gt=0, decimal_places=2)
    category: Literal["Food", "Groceries", "Transportation", "Healthcare", "Shopping", "Utilities", "Entertainment", "Other"] | None=None
    notes: str | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, title: str | None) -> str:

        if title is None:
            raise ValueError("Title cannot be None")

        return title


    @field_validator("amount")
    @classmethod
    def validate_amount(cls, amount: Decimal | None) -> Decimal:

        if amount is None:
            raise ValueError("Amount cannot be None")

        return amount


    @field_validator("category")
    @classmethod
    def validate_category(cls, category: str | None) -> str:

        if category is None:
            raise ValueError("Category cannot be None")

        return category




class ExpenseResponse(BaseModel):
    expense_id: int
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    amount: Decimal = Field(gt=0, decimal_places=2)
    category: Literal["Food", "Groceries", "Transportation", "Healthcare", "Shopping", "Utilities", "Entertainment", "Other"]
    notes: str | None = None

    















