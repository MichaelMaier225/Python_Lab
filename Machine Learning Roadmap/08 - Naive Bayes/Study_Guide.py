# # 08 - Naive Bayes
#
# **Goal:** Use conditional probability intuition and Gaussian Naive Bayes.
#
# **Before starting:** Module 05: X/y, training vs validation, fit/predict; earlier classification lessons if applicable.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. The model idea
#
# Bayes combines a prior (how common an outcome is) with likelihoods (how likely the evidence is under that outcome). Naive Bayes assumes predictors are independent given the class; GaussianNB models each numeric feature with a normal distribution within a class.

prior_win = 0.6
evidence_if_win = 0.8
evidence_if_loss = 0.3
win_weight = prior_win * evidence_if_win
loss_weight = (1 - prior_win) * evidence_if_loss
posterior = win_weight / (win_weight + loss_weight)
print(posterior)

# **Practice.** Change prior_win to 0.5 and recompute.
#
# **Check:** About 0.727.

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
# GaussianNB estimates class proportions and the mean and variance of each numeric feature for each class. fit learns these estimates.

from sklearn.naive_bayes import GaussianNB

model = GaussianNB()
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
# Each row of theta_ contains class-specific means for the input features. The class order comes from classes_. Probabilities can be overconfident when the independence assumption is poor.

print(model.classes_)
print(model.theta_.round(1))
print(model.predict_proba(X_val.iloc[:1]))

# **Practice.** Identify which class has the higher average Attack in the training data.
#
# **Check:** Inspect column index 1 of theta_.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Naive_Bayes.py. Train again excluding Speed and explain one potential limitation of the conditional independence assumption. Change only one setting at a time, compare validation accuracy and the baseline, and describe the result. These small synthetic data do not establish real-world accuracy.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 09 - Support Vector Machines](../09%20-%20Support%20Vector%20Machines/Study_Guide.ipynb).
