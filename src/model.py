import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os


# 3.2 Load & clean data (REUSE LOGIC)
df = pd.read_csv("../data/employees.csv")

df["salary"] = df["salary"].fillna(df["salary"].mean())

# 3.3 Select features & target
X = df[["experience", "department"]]
y = df["salary"]

# 3.4 Handle categorical data (VERY IMPORTANT
categorical_features = ["department"]
numeric_features = ["experience"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first"), categorical_features),
        ("num", "passthrough", numeric_features)
    ]
)

# 3.5 Build ML Pipeline (BEST PRACTICE)
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

# 3.6 Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3.7 Train the model
model.fit(X_train, y_train)
# 3.8 Evaluate the model
y_pred = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))
# 3.9 Save the model
os.makedirs("../output/model", exist_ok=True)
joblib.dump(model, "../output/model/salary_model.pkl")

# MAKE A PREDICTION (REAL TEST
sample = pd.DataFrame({
    "experience": [9],
    "department": ["IT"]
})

predicted_salary = model.predict(sample)
print("Predicted Salary:", predicted_salary[0])
