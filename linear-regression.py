import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score

# ==============================
# Load dataset
# ==============================
data = pd.read_excel("performance.xlsx")

# ==============================
# Target variable
# ==============================
y = data["WinsThisSeason"]

# ==============================
# Feature selection
# ==============================
features = [
    "RunRate",
    "PowerplayRR",
    "DeathRR",
    "BowlingEconomy",
    "WicketsTaken",
    "DotBall%",
    "PP_Bowl_Econ",
    "Death_Bowl_Econ"
]

X = data[features]

# ==============================
# Scale features
# ==============================
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ==============================
# Train-test split
# ==============================
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# ==============================
# Ridge Regression
# ==============================
model = Ridge(alpha=1.0)
model.fit(X_train, y_train)

# ==============================
# Predictions
# ==============================
y_pred = model.predict(X_test)

# ==============================
# Evaluation
# ==============================
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation (Ridge Regression)")
print("Mean Squared Error:", mse)
print("R² Score:", r2)

# ==============================
# ±1 Win Accuracy
# ==============================
within_one_win = abs(y_test.values - y_pred) <= 1
accuracy_within_one = within_one_win.mean() * 100

print(f"Accuracy within ±1 win: {accuracy_within_one:.2f}%")

# ==============================
# Actual vs Predicted table
# ==============================
results = pd.DataFrame({
    "ActualWins": y_test.values,
    "PredictedWins": y_pred
})

print("\nSample Actual vs Predicted:")
print(results.head(10))

# Save results
results.to_excel("predicted_vs_actual_wins.xlsx", index=False)

print("\nSaved file: predicted_vs_actual_wins.xlsx")

