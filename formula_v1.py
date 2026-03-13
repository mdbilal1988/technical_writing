import numpy as np

def calculate_entropy(logprobs):
    """
    VERSION 1: Standard Shannon Entropy + Sequence Length Penalty
    """
    probabilities = np.exp(logprobs)
    base_entropy = -np.sum(probabilities * logprobs)
    length = len(logprobs)
    penalty = 1.0 + 0.05 * length
    return base_entropy * penalty
