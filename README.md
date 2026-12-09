# CarWorth · Used Car Price Estimator

CS-3105 Machine Learning · Lab 07: From Trained Model to Real Use

A complete mini-project that takes a trained Linear Regression model
(from Lab 06) and turns it into something a person can actually use:
save the model, serve it through an API, and guide the user with a web form.

## Features
- Estimates the price of 6 popular used cars in Pakistan
  (Alto, Cultus VXR, Mehran VXR, City, Civic, Corolla GLI)
- Inputs: car model, year, mileage (km), fuel type (Petrol/CNG)
- Shows the price in PKR, a likely price range, and a caution when the
  model has few examples for that car
- Responsive, modern UI with dark/light mode

## Project Structure
    train.py            trains the model and saves it (joblib)
    saved-model/        model.joblib, metadata.json, input_schema.json, metrics.json
    api/                FastAPI service (main.py, schemas.py, service.py)
    ui/                 index.html, styles.css, app.js
    tests/              API tests

## API Routes
| Method | Route     | Purpose                              |
|--------|-----------|--------------------------------------|
| GET    | /options  | Valid cars and ranges for the form   |
| GET    | /health   | Is the API and model ready?          |
| POST   | /predict  | Send car details, receive an estimate|

## Model
- Data: cleaned OLX Pakistan used-car ads (pakistan_used_cars_clean.csv)
- Features: Age, KM (thousands), CNG, one-hot encoded Model
- Algorithm: scikit-learn Pipeline + LinearRegression
- Test results: MAE ≈ 1.24 lakh PKR, R² ≈ 0.90

## How to Run
    pip install -r requirements.txt
    python train.py
    python -m uvicorn api.main:app --reload

Then open http://127.0.0.1:8000 (API docs at /docs).

## Tech Stack
Python · pandas · scikit-learn · joblib · FastAPI · Uvicorn · HTML · CSS · JavaScript

## Note
This is an estimate based on listing data. It does not know the car's
condition, variant, or accident history.

## Author
Zarnab Fatima · Roll No: 2024-SE-14
Instructor: Engr. Muhammad Awais
