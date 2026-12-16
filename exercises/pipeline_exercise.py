import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

data = {
    "age": [25, 34, 45, None, 52, 23, 41, 36, 29, 60, 48, None, 31, 27, 55, 39],
    "monthly_fee": [70, 55, None, 80, 45, 90, 50, 65, None, 40, 60, 85, 75, 95, 42, 58],
    "usage_hours": [10, 30, 25, 5, 40, 8, 35, 20, 12, 45, 28, 6, 15, 7, 38, 22],
    "contract": ["monthly", "yearly", "yearly", "monthly", "two_year", "monthly",
                 "yearly", "two_year", "monthly", "two_year", "yearly", "monthly",
                 "monthly", "monthly", "two_year", "yearly"],
    "payment": ["echeck", "card", "card", "echeck", "bank", "echeck", "bank", "card",
                "echeck", "bank", "card", "echeck", "card", "echeck", "bank", "card"],
    "churn": [1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0],
}
df = pd.DataFrame(data)

X = df.drop(columns="churn")
y = df["churn"]

numeric_cols = ["age", "monthly_fee", "usage_hours"]
text_cols = ["contract", "payment"]

preprocess = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="mean"), numeric_cols),
    ("text", OneHotEncoder(handle_unknown="ignore"), text_cols),
])

model = Pipeline([
    ("preprocess", preprocess),
    ("classifier", LogisticRegression()),
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model.fit(X_train, y_train)
print("Test accuracy:", model.score(X_test, y_test))

new_customer = pd.DataFrame([{
    "age": None,
    "monthly_fee": 88,
    "usage_hours": 6,
    "contract": "monthly",
    "payment": "echeck",
}])
print("Churn prediction for new customer:", model.predict(new_customer)[0])