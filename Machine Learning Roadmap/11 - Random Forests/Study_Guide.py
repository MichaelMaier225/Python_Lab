# 11 - Random Forests
# What if 100 Gym Leaders made the call together?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# train_test_split sets aside battles so we can quiz the model on unseen rows.
from sklearn.model_selection import train_test_split
# RandomForestClassifier trains many different trees and averages their class probabilities.
from sklearn.ensemble import RandomForestClassifier

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. What do we know before the match? Damage happens later, so leave it out.
X = df[["Level", "Attack", "Speed"]]  # double brackets keep a table
y = df["Won"]  # 1 means win, 0 means loss

# 2. Save 25% for the quiz. The seed repeats the split, stratify keeps similar win rates.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 3. How does this model decide?
# Each tree samples battles with replacement and considers random subsets of stats.
# That variety helps keep one odd tree from deciding the whole match.
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# 4. How many calls did we get right? True counts as 1 when averaged.
print("First five guesses", predictions[:5])
print("Actual results   ", y_test.to_numpy()[:5])
print(f"Accuracy {(predictions == y_test).mean():.1%}")
common = y_train.mode().iloc[0]
print(f"Always guessing {common} scores {(y_test == common).mean():.1%}")

# Importance measures how much splits on a stat reduced mixed outcomes.
# A high score alone cannot prove that a stat causes wins.
for stat, importance in zip(X.columns, model.feature_importances_):
    print(f"{stat} importance {importance:.1%}")

# Your turn! Try five trees. Does the most important stat stay the same?
