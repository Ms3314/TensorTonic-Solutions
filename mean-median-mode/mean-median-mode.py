from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    # so we need the mean , median , mode 
    n = len(x)
    ans = {}
    mean = 0
    for i in x:
        mean += i
    mean = mean/n
    ans["mean"] = mean
    hmap = {}
    for i in x:
        if i not in hmap:
            hmap[i] = 1
        else:
            hmap[i] += 1
    mode = 0
    maxi = 0 # this is the 
    maxiele = 0 # this is the element
    for i in hmap:
        if hmap[i] > maxi:
            maxi = hmap[i]
            maxiele = i
    mode = maxiele
    ans["mode"] = mode
    x.sort()
    if (n % 2 == 1):
        median = x[n//2]
    else:
        median = (x[n//2] + x[(n//2)-1])/2
    ans["median"] = median
    return ans
    pass