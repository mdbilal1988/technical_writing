import numpy as np

def calculate_entropy(logprobs):
    """
    VERSION 2: Standard Shannon Entropy + Logprob Variance
    """
    probabilities = np.exp(logprobs)
    base_entropy = -np.sum(probabilities * logprobs)
    variance = np.var(logprobs)
    return base_entropy + (variance * 5)
