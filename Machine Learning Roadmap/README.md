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
