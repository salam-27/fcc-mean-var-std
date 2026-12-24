import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    grid = np.array(numbers).reshape(3, 3)

    mean_cols = grid.mean(axis=0).tolist()
    mean_rows = grid.mean(axis=1).tolist()
    mean_all = float(grid.mean())

    var_cols = grid.var(axis=0).tolist()
    var_rows = grid.var(axis=1).tolist()
    var_all = float(grid.var())

    std_cols = grid.std(axis=0).tolist()
    std_rows = grid.std(axis=1).tolist()
    std_all = float(grid.std())

    max_cols = grid.max(axis=0).tolist()
    max_rows = grid.max(axis=1).tolist()
    max_all = int(grid.max())

    min_cols = grid.min(axis=0).tolist()
    min_rows = grid.min(axis=1).tolist()
    min_all = int(grid.min())

    sum_cols = grid.sum(axis=0).tolist()
    sum_rows = grid.sum(axis=1).tolist()
    sum_all = int(grid.sum())

    return {
        "mean": [mean_cols, mean_rows, mean_all],
        "variance": [var_cols, var_rows, var_all],
        "standard deviation": [std_cols, std_rows, std_all],
        "max": [max_cols, max_rows, max_all],
        "min": [min_cols, min_rows, min_all],
        "sum": [sum_cols, sum_rows, sum_all],
    }
