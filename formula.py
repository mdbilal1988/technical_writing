import numpy as np

def calculate_entropy(logprobs):
    """
    VERSION 5: Hybrid Penalty for Extreme Low-Confidence Outliers
    """
    probabilities = np.exp(logprobs)
    base_entropy = -np.sum(probabilities * logprobs)
    min_logprob = np.min(logprobs)
    penalty = 0.0
    if min_logprob < -1.0:
        penalty = 0.5 * abs(min_logprob + 1.0)
    return base_entropy + penalty
