# 12 - Gradient Boosting
# Can Luffy improve by reviewing mistakes after each round?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# train_test_split sets aside battles so we can quiz the model on unseen rows.
from sklearn.model_selection import train_test_split
# GradientBoostingClassifier adds small trees in order, each correcting the current scores.
from sklearn.ensemble import GradientBoostingClassifier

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
# Each round learns from the gap between actual outcomes and current probabilities.
# learning_rate shrinks each correction. n_estimators sets the number of rounds.
model = GradientBoostingClassifier(
    learning_rate=0.1, n_estimators=60, max_depth=2, random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# 4. How many calls did we get right? True counts as 1 when averaged.
print("First five guesses", predictions[:5])
print("Actual results   ", y_test.to_numpy()[:5])
print(f"Accuracy {(predictions == y_test).mean():.1%}")
common = y_train.mode().iloc[0]
print(f"Always guessing {common} scores {(y_test == common).mean():.1%}")

# Compare practice and quiz results. A growing gap can signal memorization.
print(f"Training accuracy {model.score(X_train, y_train):.1%}")
for round_number, guesses in enumerate(model.staged_predict(X_test), start=1):
    if round_number in [1, 10, 30, 60]:
        print(f"Round {round_number} quiz accuracy {(guesses == y_test).mean():.1%}")

# Your turn! Lower the learning rate to 0.01. How quickly do the quiz scores change?
