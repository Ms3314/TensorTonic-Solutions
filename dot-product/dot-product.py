import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    sumi = 0
    # Write code here
    for i in range(len(x)):
        sumi += x[i]*y[i]
    # print("the sumi:: " , sumi)
    return float(sumi)