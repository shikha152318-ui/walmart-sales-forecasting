from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI(
    title="Walmart Sales Forecast API",
    description="Predict Walmart Weekly Sales",
    version="1.0"
)

model = joblib.load("model.pkl")


@app.get("/")
def home():
    return {"message": "Walmart Sales Forecast API is running"}


@app.post("/predict")
def predict(
    Store: int,
    Holiday_Flag: int,
    Temperature: float,
    Fuel_Price: float,
    CPI: float,
    Unemployment: float,
    Year: int,
    Month: int,
    Week: int,
    Day: int
):
    data = pd.DataFrame({
    "Store": [Store],
    "Holiday_Flag": [Holiday_Flag],
    "Temperature": [Temperature],
    "Fuel_Price": [Fuel_Price],
    "CPI": [CPI],
    "Unemployment": [Unemployment],
    "Year": [Year],
    "Month": [Month],
    "Week": [Week],
    "Day": [Day]
})
    prediction = model.predict(data)

    return {
        "Predicted_Weekly_Sales": round(float(prediction[0]), 2)
    }
application = app