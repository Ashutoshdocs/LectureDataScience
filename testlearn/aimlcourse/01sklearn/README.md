# Random State Variation – Scikit-learn Demo

## Objective

Demonstrate how changing `random_state` in `train_test_split()` can change:
- Which records enter the training dataset.
- Which records enter the testing dataset.
- The data learned by Linear Regression.
- Predictions and test Mean Absolute Error (MAE).

## Requirements

Python 3.9 or later is recommended.

## Setup

```bash
python -m venv .venv
```

Windows Git Bash:
```bash
source .venv/Scripts/activate
```

Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Install:
```bash
pip install scikit-learn
```

Run:
```bash
python random_state_demo.py
```

## Experiment design

All experiments use:
- The same eight student records.
- The same input feature: study hours.
- The same target: final marks.
- `test_size=0.25`.
- `LinearRegression`.
- `mean_absolute_error`.

Only `random_state` changes between the first five experiments.

## Expected observations

For this dataset, the results should be approximately:

| random_state | Test students | MAE |
|---:|---|---:|
| 10 | C, D | 1.22 |
| 20 | F, H | 0.86 |
| 42 | B, F | 1.44 |
| 100 | B, E | 1.11 |
| 7 | C, F | 1.83 |

The final reproducibility test runs state 42 twice. Both runs should use the same split and produce the same result in the same environment.

## Teaching conclusion

`random_state` does not make a model inherently better or worse. It controls the reproducibility of the randomized split. Different splits can produce different evaluation scores, especially with small datasets.

A single train/test split is not enough to conclude that one model is generally better. For a more reliable estimate, introduce cross-validation after this practical.
