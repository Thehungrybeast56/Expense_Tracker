import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def generate_summary(expenses_data):
    """Uses Pandas to group expenses by category and sum them."""
    df = pd.DataFrame(expenses_data)
    
    if df.empty:
        return {}

    # Group by category and sum the amounts
    summary = df.groupby('category')['amount'].sum().to_dict()
    return summary

def predict_next_month_budget(expenses_data):
    """Uses a simple regression model to predict next month's spending."""
    df = pd.DataFrame(expenses_data)
    
    # We need a minimum amount of data to make a prediction
    if df.empty or len(df) < 3:
        return {"error": "Not enough historical data to predict."}

    # Convert date string to datetime and extract the month
    df['date'] = pd.to_datetime(df['date'])
    df['month_num'] = df['date'].dt.month
    
    # Group by month to get total monthly spending
    monthly_totals = df.groupby('month_num')['amount'].sum().reset_index()

    # Prepare data for scikit-learn
    X = monthly_totals[['month_num']]  # Feature matrix
    y = monthly_totals['amount']       # Target vector

    # Initialize and train the Linear Regression model
    model = LinearRegression()
    model.fit(X, y)

    # Predict the budget for the upcoming month
    next_month = X['month_num'].max() + 1
    predicted_amount = model.predict(np.array([[next_month]]))[0]

    return {"predicted_budget": round(predicted_amount, 2)}