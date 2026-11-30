import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # we need to create an array with the opposite
    temparr = [[0 for _ in range(0 , len(A))] for _ in range(0 , len(A[0])) ]
    for i in range(0 , len(temparr)):
        for j in range(0 , len(temparr[0])):
            temparr[i][j] = A[j][i]
    return np.array(temparr)
            
