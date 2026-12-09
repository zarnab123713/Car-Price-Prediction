"""Train once, save once. Run:  python train.py"""
import json, platform, sys, datetime
from pathlib import Path
import joblib, numpy as np, pandas as pd, sklearn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

CSV = Path("pakistan_used_cars_clean.csv")
OUT = Path("saved-model")
# data name -> (brand, display name)
CARS = {
    "Alto": ("Suzuki", "Alto"),
    "City IVTEC": ("Honda", "City"),
    "Civic VTi Oriel Prosmatec": ("Honda", "Civic"),
    "Corolla GLI": ("Toyota", "Corolla GLI"),
    "Cultus VXR": ("Suzuki", "Cultus VXR"),
    "Mehran VXR": ("Suzuki", "Mehran VXR"),
}

df = pd.read_csv(CSV)
for c in ["Model", "Fuel", "Transaction Type"]:
    df[c] = df[c].astype(str).str.strip()
REF_YEAR = int((df["Age"] + df["Year"]).mode()[0])  # 2020, same as Lab 06

d = df[df["Model"].isin(CARS) & (df["Transaction Type"] == "Cash")
       & df["Year"].between(2005, 2018) & df["Fuel"].isin(["Petrol", "CNG"])
       & df["Price_lakh"].between(1, 40) & df["KMs Driven"].between(1000, 300000)].copy()
d["Model"] = d["Model"].replace({"Civic VTi Oriel Prosmatec": "Civic", "City IVTEC": "City"})
d["KM_k"] = d["KMs Driven"] / 1000
d["CNG"] = (d["Fuel"] == "CNG").astype(int)
d["Age"] = REF_YEAR - d["Year"]
models = sorted(d["Model"].unique())

X, y = d[["Age", "KM_k", "CNG", "Model"]], d["Price_lakh"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

pipe = Pipeline([
    ("prep", ColumnTransformer(
        [("model", OneHotEncoder(categories=[models], drop="first"), ["Model"])],
        remainder="passthrough")),
    ("lr", LinearRegression()),
])
pipe.fit(X_tr, y_tr)
p = pipe.predict(X_te)
metrics = {"test_mae_lakh": round(mean_absolute_error(y_te, p), 3),
           "test_rmse_lakh": round(float(np.sqrt(mean_squared_error(y_te, p))), 3),
           "test_r2": round(r2_score(y_te, p), 3), "n_train": len(X_tr), "n_test": len(X_te)}

OUT.mkdir(exist_ok=True)
joblib.dump(pipe, OUT / "model.joblib")

rename = {"City IVTEC": "City", "Civic VTi Oriel Prosmatec": "Civic"}
info = []
for m in models:
    g = d[d["Model"] == m]
    key = next((k for k, v in rename.items() if v == m), m)
    brand, label = CARS[key]
    info.append({"id": m, "brand": brand, "label": label, "count": int(len(g)),
                 "year_min": int(g["Year"].min()), "year_max": int(g["Year"].max()),
                 "km_max": int(g["KMs Driven"].max()), "cng_count": int(g["CNG"].sum()),
                 "median_lakh": round(float(g["Price_lakh"].median()), 2)})

(OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
(OUT / "metadata.json").write_text(json.dumps({
    "name": "used-car-price-linear-regression", "saved_on": datetime.date.today().isoformat(),
    "source_data": CSV.name, "ref_year": REF_YEAR,
    "how_made": "Cash ads, 2005-2018, Petrol/CNG, 1-40 lakh, 1k-300k km; one-hot Model (drop first) + LinearRegression; split 80/20 random_state=42",
    "python": platform.python_version(), "scikit_learn": sklearn.__version__,
    "cars": info}, indent=2))
(OUT / "input_schema.json").write_text(json.dumps({
    "model": "one of /options cars[].id", "year": "int 2000-2026 (trained on 2005-2018)",
    "km": "int 0-1,000,000 (trained on 1,000-300,000)", "fuel": "Petrol | CNG"}, indent=2))
print("Saved ->", OUT, metrics)
