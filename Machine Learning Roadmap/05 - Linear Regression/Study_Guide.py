# 05 - Linear Regression
# How much damage will Pikachu deal?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# train_test_split sets aside battles so we can quiz the model on unseen rows.
from sklearn.model_selection import train_test_split
# LinearRegression learns a starting value and how much each stat adds.
from sklearn.linear_model import LinearRegression

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. X holds clues we know before the battle. y is the number we want.
X = df[["Level", "Attack"]]
y = df["Damage"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# 2. fit learns from training rows. predict uses those rules on the quiz.
model = LinearRegression()
model.fit(X_train, y_train)
print("Base damage", model.intercept_)
print("Extra damage per Level and Attack point", model.coef_)
predictions = model.predict(X_test)

# 3. Absolute errors stop high and low guesses from canceling out.
print(f"First guess {predictions[0]:.1f}, actual {y_test.iloc[0]}")
print(f"Average miss in damage points {abs(y_test - predictions).mean():.2f}")
print(f"Always guessing the training mean misses by {abs(y_test - y_train.mean()).mean():.2f}")

# Your turn! Remove Attack from X. How much worse is the average miss?
