from pydantic import BaseModel, Field


# Request model
class ExpenseCreate(BaseModel):
    title: str
    amount: float = Field(gt=0)
    category: str


# Individual expense response
class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: str


# Create expense response
class ExpenseCreateResponse(BaseModel):
    message: str
    data: ExpenseResponse


# List expenses response
class ExpenseListResponse(BaseModel):
    message: str
    total_expenses: int
    data: list[ExpenseResponse]