from database import engine, SessionLocal
from models import Base, Prediction

Base.metadata.create_all(bind=engine)

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

# Load trained model
model = joblib.load("churn_model.pkl")
EXPECTED_COLS = list(model.feature_names_in_)

# -------- REQUEST MODEL (MATCHES FRONTEND INPUTS) --------
class PredictRequest(BaseModel):
    age: int
    income: float
    ed: int
    employ: int
    equip: int
    callcard: int
    wireless: int
    tenure: int
    tollmon: float
    longmon: float
    TotalCharges: float


# -------- DATABASE SESSION --------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "ML Churn API is running"}


# -------- SAFE PREDICT FUNCTION --------
@app.post("/predict")
def predict(request: PredictRequest, db: Session = Depends(get_db)):

    data = request.dict()

    # Create empty dataframe with model expected columns
    df = pd.DataFrame(columns=EXPECTED_COLS)
    df.loc[0] = 0

    # Fill only columns that exist in model
    for col in EXPECTED_COLS:
        if col in data:
            df.at[0, col] = data[col]

    # Run model
    pred = model.predict(df)[0]
    prob = float(model.predict_proba(df)[0][1])

    result = "Churn" if pred == 1 else "No Churn"

    # Save minimal info in database
    new_prediction = Prediction(
        customer_name="User",
        tenure=data.get("tenure", 0),
        monthly_charges=data.get("tollmon", 0),
        prediction=result,
        probability=prob
    )

    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)

    return {
        "prediction": result,
        "probability": prob
    }


# -------- GET ALL SAVED PREDICTIONS --------
@app.get("/predictions")
def get_predictions(db: Session = Depends(get_db)):

    data = db.query(Prediction).all()

    return [
        {
            "id": item.id,
            "customer_name": item.customer_name,
            "tenure": item.tenure,
            "monthly_charges": item.monthly_charges,
            "prediction": item.prediction,
            "probability": item.probability,
            "timestamp": item.timestamp
        }
        for item in data
    ]