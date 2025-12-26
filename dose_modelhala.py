import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "age": [20, 30, 40, 50, 60],
    "weight": [50, 60, 70, 80, 90],
    "dose": [200, 250, 300, 350, 400]
}

df = pd.DataFrame(data)

X = df[["age", "weight"]]
y = df["dose"]

model = LinearRegression()
model.fit(X, y)

def predict_dose(age, weight):
    return model.predict([[age, weight]])[0]
