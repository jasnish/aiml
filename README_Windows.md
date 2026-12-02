# AI & Machine Learning Lab — Execution Guide

A beginner-friendly guide to running all six Python lab programs in VS Code on Windows 10 or Windows 11.

## 1. Program filenames

Create a folder called `ML_Lab`. Save each program from the study notes as a separate Python file inside it:

| No. | Program | Filename |
|---|---|---|
| 1 | Game of 20 (Minimax with Alpha-Beta Pruning) | `game20.py` |
| 2 | Hill Climbing Search | `hill.py` |
| 3 | K-Means Clustering | `kmeans.py` |
| 4 | K-Nearest Neighbors (KNN) | `knn.py` |
| 5 | Logistic Regression | `logistic.py` |
| 6 | Gaussian Naive Bayes | `naive.py` |

Use the simplified implementations from the study notes. The originally supplied Naive Bayes code was a duplicate of Logistic Regression; use the corrected Gaussian Naive Bayes code instead.

This README contains setup and execution instructions, not the six Python source files themselves.

## 2. Install Python and VS Code (one-time setup)

1. Download Python from https://www.python.org/downloads/ and install it. If the installer offers an **Add Python to PATH** option, enable it.
2. Download VS Code from https://code.visualstudio.com/ and install it.
3. In VS Code, open Extensions (`Ctrl+Shift+X`), search for **Python** by Microsoft and install it.
4. Open a new terminal using **Terminal > New Terminal**. Select Command Prompt from the terminal dropdown.
5. Check Python:

```cmd
python --version
```

If that fails, try:

```cmd
py --version
```

## 3. Open the project folder

In VS Code, select **File > Open Folder** and choose `ML_Lab`. Create the six `.py` files using the Explorer's New File button, paste the corresponding code, and save with `Ctrl+S`.

Open the integrated terminal. Check that the files are visible:

```cmd
dir
```

If you cannot see your files, open the correct folder or change directory using `cd /d "C:\path\to\ML_Lab"` (replace the example path with your actual folder path).

## 4. Install all required libraries (one-time setup)

### Easiest method — Windows Command Prompt

In VS Code, select **Terminal > New Terminal**. Use the dropdown next to the plus button in the terminal panel to select **Command Prompt** (not WSL or Git Bash).

Run these commands individually:

```cmd
py -m pip install --upgrade pip
py -m pip install numpy matplotlib scikit-learn
py -c "import numpy, matplotlib, sklearn; print('All libraries installed successfully')"
```

If `py` is not recognized but `python --version` works, replace `py` with `python` in every command in this guide.

### Optional — separate virtual environment

This is not required for the lab if the simple installation above works. In Command Prompt, inside your project folder, run:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install numpy matplotlib scikit-learn
```

When using this environment, run the programs with `python filename.py` instead of `py filename.py`. Activate it again whenever you open a new Command Prompt. If using PowerShell, you can avoid activation and run `.\.venv\Scripts\python.exe filename.py` directly.

In VS Code, use Ctrl+Shift+P > **Python: Select Interpreter** to choose the Python installation or virtual environment you are using.

| Library | Purpose | Programs |
|---|---|---|
| NumPy | Arrays and mathematical operations | 3, 4, 5, 6 (manual version) |
| Matplotlib | Graphs and visualization | 3, 5 |
| Scikit-learn | Iris dataset, splitting, preprocessing, metrics and optional classifier | 3, 4, 5, 6 |
| collections | Counter for majority voting; included with Python | 4 |

Programs 1 and 2 require no external libraries. The Iris dataset is bundled with scikit-learn; no separate dataset download is necessary.

## 5. Execute the programs

The following commands use the Windows Python launcher (`py`) in Command Prompt. Make sure the terminal is inside `ML_Lab` by running `dir`. If using the activated virtual environment, substitute `python` for `py`.

### Program 1 — Game of 20

```cmd
py game20.py
```

Enter `1`, `2` or `3` whenever prompted, pressing Enter after each move. The AI chooses its move automatically using Minimax and alpha-beta pruning. The game ends when the total reaches 20 or more.

Example interaction (simplified version):

```text
Enter 1, 2 or 3: 2
Your total: 2
AI adds: 2 Total: 4
Enter 1, 2 or 3: 3
Your total: 7
AI adds: 1 Total: 8
Enter 1, 2 or 3: 2
Your total: 10
AI adds: 2 Total: 12
Enter 1, 2 or 3: 3
Your total: 15
AI adds: 1 Total: 16
Enter 1, 2 or 3: 1
Your total: 17
AI adds: 3 Total: 20
AI wins!
```

No graph is generated. Enter integers only; letters will cause a ValueError in the supplied implementations.

### Program 2 — Hill Climbing Search

```cmd
py hill.py
```

When prompted for the function, enter:

```text
-(x-2)**2 + 4
```

When prompted for the starting value, enter:

```text
0
```

Expected result (minor floating-point differences are normal):

```text
Maxima found at x = 2.0000000000000013
Maximum value = 4.0
```

Other practice inputs:

| Function | Start | Approximate x | Maximum value |
|---|---:|---:|---:|
| `-(x-5)**2+10` | 0 | 5 | 10 |
| `-x**2` | 3 | 0 | 0 |
| `-(x+3)**2+9` | 0 | -3 | 9 |

Use `**` for powers, not `^`. Enter only your own trusted mathematical expressions because the program uses `eval()`, which can execute arbitrary Python expressions. Hill climbing is not guaranteed to find a global maximum for every function.

### Program 3 — K-Means Clustering

```cmd
py kmeans.py
```

No input is required. A scatter plot should appear showing Iris flowers grouped into three coloured clusters and black X markers representing centroids. The algorithm uses four features but plots only sepal length and width. Results and cluster colours can change between runs because initialization is random.

To save the graph, optionally insert the following line immediately before `plt.show()`:

```python
plt.savefig('kmeans.png')
```

Close the plot window to return to the terminal.

### Program 4 — KNN

```cmd
py knn.py
```

No input is required. The terminal displays accuracy, predicted species, a confusion matrix and a classification report. The supplied split uses 105 training samples, 45 testing samples and K=3.

Accuracy is displayed as a fraction between 0 and 1 (for example, 0.9778 means 97.78%). The confusion matrix has actual classes as rows and predicted classes as columns. The diagonal entries count correct predictions.

No graph is generated.

### Program 5 — Logistic Regression

```cmd
py logistic.py
```

No input is required. The program uses two Iris features to distinguish Setosa (0) from non-Setosa (1). The terminal displays the accuracy. The simplified version displays a decision boundary graph and saves it as `plot.png` in the current working directory.

The original version saves a shaded decision-region plot but does not call `plt.show()`. Open `plot.png` in VS Code's Explorer or add `plt.show()` after `plt.savefig('plot.png')` to display it.

### Program 6 — Gaussian Naive Bayes

```cmd
py naive.py
```

No input is required. Either the corrected manual Gaussian Naive Bayes implementation or the shorter `GaussianNB` version can be saved as `naive.py`, depending on what your examiner permits.

The terminal displays accuracy, a confusion matrix and a classification report for the three Iris species. No graph is generated.

## 6. Troubleshooting

| Error / problem | Fix |
|---|---|
| `python is not recognized` | Try `py --version` on Windows; install Python if needed, then reopen VS Code. |
| `ModuleNotFoundError: No module named 'numpy'` | Run `py -m pip install numpy` in the same environment used to run the program. |
| `No module named 'sklearn'` | Run `py -m pip install scikit-learn`. |
| `No module named 'matplotlib'` | Run `py -m pip install matplotlib`. |
| `can't open file` / `No such file or directory` | Check your filename, current folder and `.py` extension using `dir`. |
| `IndentationError` | Preserve indentation (normally four spaces per block). |
| `SyntaxError` | Check colons, brackets, quotes and copied code. |
| `ValueError` in Game of 20 | Enter a valid integer, not letters. |
| Hill Climbing gives unexpected results | Check the function syntax, starting value and step size. |
| Plot does not appear | Ensure `plt.show()` is present; save with `plt.savefig()` before showing. On headless systems, use the Agg backend as described below. |
| K-Means results change | Random initial centroids cause different runs; this is normal. |
| Terminal seems stuck after plotting | Close the graph window or press Ctrl+C to interrupt if necessary. |

### If a graph does not appear on Windows

Make sure `plt.show()` is present at the end of the program. To save the graph instead, add `plt.savefig('graph.png')` before `plt.show()` and open the image from File Explorer. For Logistic Regression, the supplied code already saves `plot.png`.

Avoid naming your own files `numpy.py`, `sklearn.py`, `matplotlib.py` or `collections.py`, as this can interfere with imports.

## 7. Quick exam-day command sheet

Once Python and the libraries are ready, the only commands you need are:

```cmd
py game20.py
py hill.py
py kmeans.py
py knn.py
py logistic.py
py naive.py
```

Run these individually, not all at once. Only the first two programs require keyboard input.

| Program | Input | Output |
|---|---|---|
| Game of 20 | 1, 2 or 3 each turn | Game totals and winner |
| Hill Climbing | `-(x-2)**2+4`, then `0` | x approximately 2, value 4 |
| K-Means | None | Cluster scatter plot |
| KNN | None | Accuracy, predictions, confusion matrix, report |
| Logistic Regression | None | Accuracy and decision boundary (`plot.png`) |
| Naive Bayes | None | Accuracy, confusion matrix, report |

Remember: install libraries once, save your code, use the same Python interpreter, and run the corresponding filename. Exact accuracy values depend on the implementation and data split; the execution instructions do not guarantee a particular score.
