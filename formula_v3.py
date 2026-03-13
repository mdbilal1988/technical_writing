import numpy as np

def calculate_entropy(logprobs):
    """
    VERSION 3: Renyi Entropy
    """
    probabilities = np.exp(logprobs)
    alpha = 2.0
    renyi = (1.0 / (1.0 - alpha)) * np.log(np.sum(probabilities ** alpha))
    return renyi
