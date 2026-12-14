# 15 - Neural Networks
# Can a tiny neural network learn a battle strategy?
# Guess first, then run this file. These are made-up tournament stats.

# Path finds the CSV from this script, even if you run it from another folder.
from pathlib import Path
# pandas reads the CSV into a table called a DataFrame. pd is its nickname.
import pandas as pd
# train_test_split sets aside battles so we can quiz the model on unseen rows.
from sklearn.model_selection import train_test_split
# StandardScaler puts stats on a comparable scale by centering and dividing by their spread.
from sklearn.preprocessing import StandardScaler
# MLPClassifier learns weights connecting input stats to hidden units and a final prediction.
from sklearn.neural_network import MLPClassifier

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
df = pd.read_csv(data_file)

# 1. What do we know before the match? Damage happens later, so leave it out.
X = df[["Level", "Attack", "Speed"]]  # double brackets keep a table
y = df["Won"]  # 1 means win, 0 means loss

# 2. Save 25% for the quiz. The seed repeats the split, stratify keeps similar win rates.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Learn the scale from training battles only. Reuse it so the quiz stays fair.
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 3. How does this model decide?
# Each hidden unit combines stats, then ReLU turns negative results into zero.
# (8,) means one layer of eight units. (8, 4) would give two layers.
# Adam adjusts weights to reduce loss, a penalty for poor predictions.
model = MLPClassifier(
    hidden_layer_sizes=(8,), activation="relu", solver="adam",
    learning_rate_init=0.01, max_iter=1500, random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# 4. How many calls did we get right? True counts as 1 when averaged.
print("First five guesses", predictions[:5])
print("Actual results   ", y_test.to_numpy()[:5])
print(f"Accuracy {(predictions == y_test).mean():.1%}")
common = y_train.mode().iloc[0]
print(f"Always guessing {common} scores {(y_test == common).mean():.1%}")

print("Training passes", model.n_iter_)
print(f"Training loss went from {model.loss_curve_[0]:.3f} to {model.loss_curve_[-1]:.3f}")
print(f"Training accuracy {model.score(X_train, y_train):.1%}")
# Low training loss alone cannot tell us how well we handle new battles.

# Your turn! Try (8, 4). Did the extra layer help on training battles, quiz battles or both?
