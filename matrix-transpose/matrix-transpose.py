import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    n, m = len(A), len(A[0])
    if n == 0:
        return np.array([])
    if m == 0:
        return np.array([[] for _ in range(0)])
    ans = [[0] * n for _ in range(m)]

    for i in range(0, n):
        for j in range(0, m):
            ans[j][i] = A[i][j]
    return np.array(ans)

