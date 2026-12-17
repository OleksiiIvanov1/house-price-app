from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
import joblib

print("Loading dataset...")
data = fetch_california_housing(as_frame=True)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(data.data, data.target)
joblib.dump(model, "model.joblib")

print("Model trained and saved successfully!")
