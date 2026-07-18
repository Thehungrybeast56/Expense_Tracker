from fastapi import FastAPI
from app.schemas import ExpensePayload
from app.analytics import generate_summary, predict_next_month_budget

app = FastAPI(title="Expense Analytics Engine")

@app.post("/summary")
def get_summary(payload: ExpensePayload):
    # Convert the validated Pydantic objects into a list of standard dictionaries
    data = [expense.dict() for expense in payload.expenses]
    
    # Pass the data to the analytics function
    result = generate_summary(data)
    return {"category_summary": result}

@app.post("/predict")
def get_prediction(payload: ExpensePayload):
    # Convert data and pass it to the scikit-learn function
    data = [expense.dict() for expense in payload.expenses]
    
    result = predict_next_month_budget(data)
    return result