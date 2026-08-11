import numpy as np
import scipy

def solve_fredholm(alpha, a, b, n, k_func, f_func):
    steps = []
    
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    S = np.linspace(a, b, n + 1)
    
    steps.append(f"h = (b - a) / n = {h}")
    steps.append(f"x = {x}")
    steps.append(f"S = {S}")

    f_values = f_func(x)
    steps.append(f"f_values = {f_values}")

    A = np.zeros((n + 1, n + 1))
    b_vec = f_values
    steps.append(f"b_vec = {b_vec}")

    for i in range(n + 1):
        for j in range(n + 1):
            if j == 0 or j == n:
                weight = 1
            elif j % 2 == 1:
                weight = 4
            else:
                weight = 2
            A[i, j] = -alpha * h / 3 * k_func(x[i], S[j]) * weight
        A[i, i] += 1
    steps.append(f"A = {A}")

    y = scipy.linalg.solve(A, b_vec)
    steps.append(f"y = {y}")

    return x, y, f_values, A, b_vec, steps


def solve_volterra(alpha, a, b, n, k_func, f_func):
    steps = []

    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    S = np.linspace(a, b, n + 1)
    
    steps.append(f"h = (b - a) / n = {h}")
    steps.append(f"x = {x}")
    steps.append(f"S = {S}")

    f_values = f_func(x)
    steps.append(f"f_values = {f_values}")

    A = np.zeros((n + 1, n + 1))
    b_vec = f_values
    steps.append(f"b_vec = {b_vec}")

    for i in range(n + 1):
        for j in range(n + 1):
            if j <= i:
                if j == 0 or j == n:
                    weight = 1
                elif j % 2 == 1:
                    weight = 4
                else:
                    weight = 2
                A[i, j] = -alpha * h / 3 * k_func(x[i], S[j]) * weight
        A[i, i] += 1
    steps.append(f"A = {A}")

    y = np.zeros(n + 1)
    for i in range(n + 1):
        y[i] = (b_vec[i] - np.dot(A[i, :i], y[:i])) / A[i, i]
    steps.append(f"y = {y}")

    return x, y, f_values, A, b_vec, steps
