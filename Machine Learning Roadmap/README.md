# Pokémon battles on the Grand Line

Start in 01. Open `Study_Guide.py` beside the original practice file. Guess what each print will show, run it, then try the challenge at the bottom. Close the guide and use the comments in the practice file to rebuild it from memory.

## First run

From this folder with Python 3 installed, run

```sh
python -m pip install numpy pandas matplotlib scikit-learn
python "01 - Python Fundamentals/Study_Guide.py"
```

You can also open any guide in your editor and hit Run. Keep the folders together so Python can find [the battles](Data/battles.csv). Install scikit-learn to use imports named sklearn.

## Read the scoreboard

These 96 fictional practice battles use invented stats. Pokémon can appear more than once. Crew is the captain for that round. Level, Attack and Speed are known before the battle. Damage is points dealt and Won is 1 for a win or 0 for a loss. A blank Snack means the recorder forgot to write it down.

- **01–04** Explore the same rows as dictionaries, arrays, tables and charts. Can you explain why a crew with more wins might have a lower win rate?
- **05** Predict damage. A smaller average miss is better. Can you beat the training average?
- **06–12 and 15** Predict wins. Write down each model's accuracy and compare it with always guessing the most common training outcome. Each quiz has only 24 battles, so one miss changes the score by about four percentage points. Even a perfect round here doesn't guarantee a perfect next round.
- **13–14** Hide the results. K-Means gives each row a group. PCA gives each row coordinates on a map. Can you explain why two dots might overlap?

For practice, change one setting at a time and repeat the quiz. In a real project, use a separate validation set to pick settings and save the final test for the end.

## Study on your phone

Tap a lesson to open Colab. Read the saved results or run the cells in order. Choose **File → Save a copy in Drive** to keep your edits. Each lesson loads the battle data automatically.

- [01 - Python Fundamentals](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/01%20-%20Python%20Fundamentals/Study_Guide.ipynb)
- [02 - NumPy](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/02%20-%20NumPy/Study_Guide.ipynb)
- [03 - Pandas](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/03%20-%20Pandas/Study_Guide.ipynb)
- [04 - Data Visualization](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/04%20-%20Data%20Visualization/Study_Guide.ipynb)
- [05 - Linear Regression](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/05%20-%20Linear%20Regression/Study_Guide.ipynb)
- [06 - Logistic Regression](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/06%20-%20Logistic%20Regression/Study_Guide.ipynb)
- [07 - K-Nearest Neighbors](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/07%20-%20K-Nearest%20Neighbors/Study_Guide.ipynb)
- [08 - Naive Bayes](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/08%20-%20Naive%20Bayes/Study_Guide.ipynb)
- [09 - Support Vector Machines](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/09%20-%20Support%20Vector%20Machines/Study_Guide.ipynb)
- [10 - Decision Trees](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/10%20-%20Decision%20Trees/Study_Guide.ipynb)
- [11 - Random Forests](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/11%20-%20Random%20Forests/Study_Guide.ipynb)
- [12 - Gradient Boosting](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/12%20-%20Gradient%20Boosting/Study_Guide.ipynb)
- [13 - K-Means Clustering](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/13%20-%20K-Means%20Clustering/Study_Guide.ipynb)
- [14 - Principal Component Analysis](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/14%20-%20Principal%20Component%20Analysis/Study_Guide.ipynb)
- [15 - Neural Networks](https://colab.research.google.com/github/MichaelMaier225/Python_Lab/blob/main/Machine%20Learning%20Roadmap/15%20-%20Neural%20Networks/Study_Guide.ipynb)
