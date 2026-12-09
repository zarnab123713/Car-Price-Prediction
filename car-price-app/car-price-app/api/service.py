import json
from pathlib import Path
import joblib, pandas as pd

BASE = Path(__file__).resolve().parent.parent / "saved-model"


class PriceService:
    def __init__(self, folder: Path = BASE):
        self.pipe = joblib.load(folder / "model.joblib")
        self.meta = json.loads((folder / "metadata.json").read_text())
        self.metrics = json.loads((folder / "metrics.json").read_text())
        self.cars = {c["id"]: c for c in self.meta["cars"]}

    def options(self) -> dict:
        return {"cars": self.meta["cars"], "fuels": ["Petrol", "CNG"],
                "year_range": [2005, 2018], "ref_year": self.meta["ref_year"],
                "mae_lakh": self.metrics["test_mae_lakh"], "r2": self.metrics["test_r2"]}

    def predict(self, model: str, year: int, km: int, fuel: str) -> dict:
        car = self.cars[model]
        row = pd.DataFrame([{"Age": self.meta["ref_year"] - year, "KM_k": km / 1000,
                             "CNG": int(fuel == "CNG"), "Model": model}])
        lakh = max(float(self.pipe.predict(row)[0]), 0.5)
        mae = self.metrics["test_mae_lakh"]
        notes = []
        if not car["year_min"] <= year <= car["year_max"]:
            notes.append(f"Year {year} is outside the {car['year_min']}-{car['year_max']} ads this model saw for {car['label']}; treat the estimate as a rough guess.")
        if km > car["km_max"]:
            notes.append("This mileage is higher than any example for this car.")
        if car["count"] < 400:
            notes.append(f"Only {car['count']} examples of {car['label']} were used, so the estimate is less certain.")
        if fuel == "CNG" and car["cng_count"] < 30:
            notes.append("Very few CNG examples exist for this car.")
        r = lambda v: int(round(v * 100000, -3))
        return {"estimate_lakh": round(lakh, 2), "estimate_pkr": r(lakh),
                "low_pkr": r(max(lakh - mae, 0.5)), "high_pkr": r(lakh + mae),
                "currency": "PKR", "warning": " ".join(notes) or None}
