from fastapi import FastAPI
from app.routers.health import router as health_router
from app.routers.expenses import router as expense_router

app = FastAPI(title="Expense Tracker API")

app.include_router(health_router)
app.include_router(expense_router)





