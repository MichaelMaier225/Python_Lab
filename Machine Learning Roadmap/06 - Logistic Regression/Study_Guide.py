# # 06 - Logistic Regression
#
# **Goal:** Predict binary labels and interpret probabilities and thresholds.
#
# **Before starting:** Module 05: X/y, training vs validation, fit/predict; earlier classification lessons if applicable.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. The model idea
#
# Logistic regression turns a weighted score into a probability using the sigmoid function. A threshold of 0.5 normally turns probability into a label. The threshold can be adjusted depending on the cost of errors.

import math

score = 1.0
probability = 1 / (1 + math.exp(-score))
print(probability)
print(int(probability >= 0.5))

# **Practice.** Repeat for score = -1 and then score = 0.
#
# **Check:** About 0.269 and 0.5.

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

# ## 4. Scale features
#
# Many models are sensitive to feature magnitude. StandardScaler subtracts each training column’s mean and divides by its standard deviation. fit_transform learns the training statistics and applies them; transform reuses the same statistics on validation. Never fit a scaler on validation rows.

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)
print(X_train[:2].round(2))

# ## 5. Train and predict
#
# LogisticRegression learns a weighted score and converts it to a probability. max_iter allows up to 1000 optimizer iterations.

from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)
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
# predict_proba returns a probability for each class. Column 1 corresponds to class 1 because classes_ is [0, 1]. A higher threshold usually produces fewer positive predictions; it does not automatically improve accuracy.

print(model.classes_)
chances = model.predict_proba(X_val)[:, 1]
print(chances[:5].round(2))
print((chances >= 0.7).sum())

# **Practice.** Compare the number of predicted wins at thresholds 0.5 and 0.8.
#
# **Check:** The higher threshold cannot select more rows.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Logistic_Regression.py and explain why a probability of 0.65 is predicted as a win at 0.5 but not at 0.8. Change only one setting at a time, compare validation accuracy and the baseline, and describe the result. These small synthetic data do not establish real-world accuracy.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 07 - K-Nearest Neighbors](../07%20-%20K-Nearest%20Neighbors/Study_Guide.ipynb).
