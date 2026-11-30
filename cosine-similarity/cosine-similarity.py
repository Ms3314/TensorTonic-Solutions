import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dot = np.dot(a , b)
    anorm = np.linalg.norm(a)
    bnorm = np.linalg.norm(b)
    
    print(anorm.dtype , anorm  , bnorm.dtype , bnorm ,  type(bnorm.dtype))
    if (anorm == 0.0 or bnorm == 0.0):
        return 0
    if anorm.dtype == 'float64' and bnorm.dtype == 'float64' :
        return dot/(anorm*bnorm)
    else:
        return 0