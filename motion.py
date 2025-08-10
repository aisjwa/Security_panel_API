import numpy as np

def detect(prev, curr, thresh=20.0):
    # simple pixel-diff detector
    diff = np.abs(curr.astype(float) - prev.astype(float)).mean()
    return diff > thresh, diff
