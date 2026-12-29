# # 11 - Random Forests
#
# **Goal:** Understand how an ensemble of randomized trees reduces reliance on a single tree.
#
# **Before starting:** Module 05: X/y, training vs validation, fit/predict; earlier classification lessons if applicable.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. The model idea
#
# A random forest trains multiple trees with random samples and feature subsets. Averaging probability estimates can stabilize predictions relative to one tree. Here is a tiny demonstration of averaging three class-1 probabilities.

probabilities = [0.2, 0.7, 0.9]
average = sum(probabilities) / len(probabilities)
print(average)
print(int(average >= 0.5))

# **Practice.** Replace the 0.9 with 0.1 and recalculate.
#
# **Check:** About 0.333, label 0.

# Write your own code here.

# ## Load the local dataset
#
# You saw CSV files in module 01. Here we use pandas to read them into a DataFrame (a table). The usual notebook location is inside the module folder. The first line records the relative path; the next line reads the table. In Colab, where the repository is not on disk, the same unchanged CSV is loaded from GitHub instead. You do not need to memorize the path-checking setup.

from pathlib import Path
import pandas as pd

data_file = Path(__file__).resolve().parents[1] / "Data" / "battles.csv"
if not data_file.exists():
    data_file = "https://raw.githubusercontent.com/MichaelMaier225/Python_Lab/main/Machine%20Learning%20Roadmap/Data/battles.csv"

df = pd.read_csv(data_file)
print(df.head(3))

# ## 2. Features and labels
#
# This is classification: predict a discrete class (0 = loss, 1 = win). Select only information available before the match; Damage happens during the battle and would leak information. Inspect the number of rows and columns.

X = df[["Level", "Attack", "Speed"]]
y = df["Won"]
print(X.shape)
print(y.value_counts())

# ## 3. Split the data
#
# The training rows are used to learn; validation rows are used to compare settings. stratify=y keeps similar class proportions; random_state=42 reproduces the same split across modules. test_size is the API name for the fraction held out; here we use those rows as validation. A real project also reserves a separate untouched test set. Repeated Pokémon names mean this split tests new battle rows, not necessarily unseen Pokémon.

from sklearn.model_selection import train_test_split

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print(X_train.shape, X_val.shape)
print(y_train.value_counts(normalize=True))
print(y_val.value_counts(normalize=True))

# **Practice.** Explain why it would be misleading to evaluate only on training rows.
#
# **Check:** Training performance can reward memorization.

# Write your own code here.

# ## 4. Train and predict
#
# RandomForestClassifier builds many trees, each usually trained on a bootstrap sample (sampling with replacement) and considering random feature subsets.

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_val)
print(predictions[:5])

# ## Evaluate against a baseline
#
# Accuracy is the fraction of correct labels. Compare it with a rule that always predicts the majority class from the training set. The confusion matrix rows are actual classes and columns are predicted classes, in order 0, 1. With only 24 validation rows, one correct prediction changes accuracy by about 4.2 percentage points.

from sklearn.metrics import accuracy_score, confusion_matrix

print("True labels:", y_val.to_numpy()[:5])
print("Accuracy:", accuracy_score(y_val, predictions))
common = y_train.mode().iloc[0]
print("Baseline:", (y_val == common).mean())
print(confusion_matrix(y_val, predictions, labels=[0, 1]))

# **Practice.** Find how many actual wins were predicted as losses, using the confusion matrix.
#
# **Check:** Row 1, column 0 (zero-based indexing).

# Write your own code here.

# ## Inspect the model
#
# feature_importances_ summarizes impurity reductions attributed to each feature. It is not causal evidence and can favor some types of features. Compare accuracy with module 10 using the same split.

for feature, importance in zip(X.columns, model.feature_importances_):
    print(feature, round(importance, 3))
print("Training accuracy:", model.score(X_train, y_train))

# **Practice.** Compare 5 trees with 100 trees. Which is more stable across different random seeds?
#
# **Check:** Run several seeds, not just one; no guaranteed winner on this dataset.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Random_Forests.py, compare a single tree against a forest, and explain one limitation of feature importance. Change only one setting at a time, compare validation accuracy and the baseline, and describe the result. These small synthetic data do not establish real-world accuracy.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 12 - Gradient Boosting](../12%20-%20Gradient%20Boosting/Study_Guide.ipynb).
