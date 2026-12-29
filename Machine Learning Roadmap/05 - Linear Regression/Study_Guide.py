# # 05 - Linear Regression
#
# **Goal:** Train and evaluate a numerical prediction model using a held-out practice set.
#
# **Before starting:** Modules 01–04; comfortable with tables, arrays, and simple arithmetic.
#
# Run one example at a time. Predict its output, then type the practice code yourself. The check notes describe the expected result, not the solution. If you get stuck, read the explanation and modify the example before moving on.

# ## 1. A prediction rule by hand
#
# Regression predicts a number. In a straight-line model, prediction = intercept + slope × input. The intercept is the starting value; the slope is how much the predicted value changes per input unit.

level = 20
intercept = 10
slope = 2
prediction = intercept + slope * level
print(prediction)

# **Practice.** Use the same rule for levels 10 and 30.
#
# **Check:** 30 and 70.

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

# ## 2. Features and target
#
# X contains inputs (two brackets keep a table, even with one column). y contains the target we want to predict. Damage is numeric and is not an input when predicting itself. Inspect the shapes before training.

X = df[["Level", "Attack"]]
y = df["Damage"]
print(X.head())
print(y.head())
print(X.shape, y.shape)

# **Practice.** Create an X containing only Attack and inspect its shape. Do not replace X from the example unless you plan to rerun the following cells.
#
# **Check:** 96 rows, 1 column.

# Write your own code here.

# ## 3. Hold out rows
#
# A model must be evaluated on rows it did not train on. train_test_split returns four objects: training features, holdout features, training targets and holdout targets. random_state makes selection reproducible. Here the holdout is for practice, not a final untouched test set.

from sklearn.model_selection import train_test_split

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.25, random_state=42
)
print(X_train.shape, X_val.shape)

# **Practice.** Calculate the fraction of rows held out.
#
# **Check:** 24 / 96 = 0.25.

# Write your own code here.

# ## 4. Fit, predict and interpret
#
# LinearRegression minimizes squared residuals on the training set. fit() learns coefficients; predict() uses them to produce outputs for new rows. coef_ gives slopes in the same order as the feature columns.

from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_val)
print(model.intercept_)
print(model.coef_)
print(predictions[:3])

# **Practice.** Print the predicted and actual damage for the first validation row.
#
# **Check:** One prediction and one actual value for the same row; use y_val.iloc[0].

# Write your own code here.

# ## 5. Error and a baseline
#
# Mean absolute error (MAE) averages the size of each miss, in damage units. A baseline is a simple rule to beat, here predicting the training mean for every validation row.

from sklearn.metrics import mean_absolute_error

mae = mean_absolute_error(y_val, predictions)
baseline = abs(y_val - y_train.mean()).mean()
print("Model MAE:", mae)
print("Baseline MAE:", baseline)

# **Practice.** Repeat training using Attack only; compare the MAE.
#
# **Check:** Keep the same split seed and validation fraction; lower is better, but improvement is not guaranteed.

# Write your own code here.

# ## Independent checkpoint
#
# Complete Linear_Regression.py without copying. Train a model using Level and Speed, compare its MAE against the training-mean baseline, and explain the coefficients in plain language.
#
# Try without copying the worked examples. You are ready to move on when you can explain your code and recreate it without looking.

# Write your checkpoint solution here.

# Next: [ 06 - Logistic Regression](../06%20-%20Logistic%20Regression/Study_Guide.ipynb).
