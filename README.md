## 🚗 CarWorth · Used Car Price Estimator
From a trained model to a real, usable product


CS-3105 Machine Learning · Lab 07

## ✨ Features · 🏗️ Architecture · 🚀 Quick Start · 🔌 API · 📊 Model

## 📖 About

we trained a Multiple Linear Regression model on used-car ads from OLX Pakistan. A trained model inside a notebook is not useful to a real person, so this project turns it into a complete mini-product:

💾 Save the model → ⚡ Serve it through an API → 🎨 Guide the user with a clean web form → 💰 Show a clear price estimate

## ✨ Features
🚘 Estimates prices for 6 popular cars in Pakistan: Alto, Cultus VXR, Mehran VXR, City, Civic and Corolla GLI

🎛️ Simple inputs: car model, year, mileage (km) and fuel type (Petrol / CNG)

💰 Shows the estimate in PKR and lakh, with an animated result

📏 Displays a likely price range based on the model's typical error

⚠️ Shows a caution when the model has few examples for a car or the input is outside its training range

🌗 Dark / light theme and a responsive layout for phones

🟢 Live API status indicator

✅ Input is validated twice: in the form and again in the API



## 🏗️ Architecture

 👤 Person              🌐 Website              ⚡ FastAPI              🧠 Saved model
 
┌──────────┐  fills     ┌───────────┐  POST     ┌───────────┐  load    ┌───────────────┐

│  Picks a │  ───────▶  │ index.html│ ───────▶ │ /predict  │ ──────▶  │ model.joblib  │

│   car    │             │  app.js   │ ◀─────── │ /options  │ ◀──────  │ (Pipeline)    │

└──────────┘  ◀───────  └───────────┘   JSON    │ /health   │ estimate └───────────────┘

              estimate                           └───────────┘

## 📁 Project Structure

car-price-app/

├── 📄 train.py                  # trains the model once and saves it

├── 📄 requirements.txt          # Python dependencies

├── 📊 pakistan_used_cars_clean.csv   # cleaned OLX Pakistan data

│

├── 💾 saved-model/

│   ├── model.joblib             # fitted scikit-learn pipeline

│   ├── metadata.json            # name, date, source data, versions

│   ├── input_schema.json        # fields the API expects

│   └── metrics.json             # test MAE, RMSE, R²

│

├── ⚡ api/

│   ├── main.py                  # starts the app, defines routes

│   ├── schemas.py               # request / response validation

│   └── service.py               # loads the model, makes estimates

│

├── 🎨 ui/

│   ├── index.html               # page structure

│   ├── styles.css               # look and feel

│   └── app.js                   # loads options, sends request, shows result

│

└── 🧪 tests/

    └── test_api.py              # good and bad request checks
    

## 🚀 Quick Start
1️⃣ Clone the repository

bash

git clone https://github.com/<your-username>/<your-repo>.git

cd <your-repo>

2️⃣ Install dependencies

bash

python -m pip install -r requirements.txt

3️⃣ Train and save the model

bash

python train.py


You should see Saved -> saved-model with the test metrics.


4️⃣ Start the app

bash

python -m uvicorn api.main:app --reload

5️⃣ Open it 🎉


## What	Link

🌐 Website https://car-price-prediction-five-theta.vercel.app/

📚 API docs (Swagger)	http://127.0.0.1:8000/docs

🧪 Run the tests

bash

python -m pytest -q tests

## 🔌 API Reference

Method	Route	Purpose

GET	/health	Is the API and model ready?

GET	/options	Valid cars, year range and model quality for the form

POST	/predict	Send car details, receive a price estimate


Request · POST /predict

json

{
  "model": "Civic",
  
  "year": 2014,
  
  "km": 85000,
  
  "fuel": "Petrol"
  
}


Response


json

{
  "estimate_lakh": 18.36,
  
  "estimate_pkr": 1836000,
  
  "low_pkr": 1712000,
  
  "high_pkr": 1960000,
  
  "currency": "PKR",
  
  "warning": "Only 318 examples of Civic were used, so the estimate is less certain."
  
}

Invalid input (unknown car, impossible year, negative km) returns a clear 422 error message instead of a blank result.

## 📊 The Model

**Item	Detail**
🗂️ **Data	Cleaned OLX Pakistan used-car ads**

🧹 **Filters	Cash ads** · 2005–2018 · **Petrol/CNG** · 1–40 lakh · 1,000–300,000 km

🧩 **Features	Age**, KM_k (km in thousands), CNG, one-hot Model

⚙️ **Algorithm	scikit-learn Pipeline with LinearRegression**

✂️ **Split	80 / 20, random_state=42**

💾 **Saved with	joblib**

📈 **Test-set results**

Metric	Value

Mean Absolute Error (MAE)	≈ 1.24 lakh PKR

RMSE	≈ 1.83 lakh PKR

R²	≈ 0.90

🧰 **Tech Stack**

Layer	Tools

🧪 Data & ML	pandas, NumPy, scikit-learn

💾 Saving	joblib

⚡ API	FastAPI, Pydantic, Uvicorn

🎨 Frontend	HTML, CSS, JavaScript

✅ Testing	pytest

⚠️ **Limitations**

📅 Age is calculated from the dataset's reference year (2020), so estimates reflect that market period.

🔧 The model does not know about condition, variant, modifications or accident history.

📉 A straight-line model assumes every car loses value in the same way per year, which is only an approximation.

🧾 Some listings may contain typing mistakes (for example a missing digit), and linear regression is sensitive to such outliers.

💡 Treat the result as a guide, not a final valuation.

🌱 Future Improvements

🚙 Add more car models and brands

🌳 Try non-linear models such as Random Forest or Gradient Boosting

🏷️ Add city, variant and condition as inputs

🔄 Retrain regularly with fresh listings

☁️ Deploy online (Render / Vercel)

## 👩‍💻 Author

Zarnab Fatima · 

## 🎓 Course: CS-3105 Machine Learning 
Lab 👨‍🏫 Instructor: Engr. Muhammad Awais

⭐ If you found this project useful, give it a star!
