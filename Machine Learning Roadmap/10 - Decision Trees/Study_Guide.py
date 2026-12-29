# # 10 - Decision Trees
#
# **Goal:** Train and interpret a decision tree.
#
# **Before starting:** Module 05: X/y, training vs validation, fit/predict; earlier classification lessons if applicable.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. The model idea
#
# A tree asks a series of questions about features. Each split aims for purer groups of class labels; a leaf makes the final prediction. Depth limits how many questions can appear along a path.

def simple_tree(attack, level):
    if attack >= 70:
        return 1
    if level >= 40:
        return 1
    return 0

print(simple_tree(75, 12))
print(simple_tree(50, 20))

# **Practice.** Trace simple_tree(50, 45) by hand.
#
# **Check:** 1.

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
# DecisionTreeClassifier learns split thresholds from training data. max_depth controls complexity; no scaling is needed for the split comparisons.

from sklearn.tree import DecisionTreeClassifier, export_text

model = DecisionTreeClassifier(max_depth=3, random_state=42)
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
# export_text prints learned split rules. To trace one prediction, start at the first rule and follow the branch matching the feature value. Compare training and validation accuracy to look for overfitting.

print(export_text(model, feature_names=list(X.columns)))
print(X_val.iloc[0])
print("Predicted:", predictions[0])
print("Training accuracy:", model.score(X_train, y_train))

# **Practice.** Train depth 1 and depth 5 trees. Compare training and validation accuracy.
#
# **Check:** A deeper tree can fit more complex patterns but may not improve validation.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Decision_Trees.py. Trace one held-out row through the printed rules and explain the predicted class. Change only one setting at a time, compare validation accuracy and the baseline, and describe the result. These small synthetic data do not establish real-world accuracy.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 11 - Random Forests](../11%20-%20Random%20Forests/Study_Guide.ipynb).
