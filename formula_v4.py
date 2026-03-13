import numpy as np

def calculate_entropy(logprobs):
    """
    VERSION 4: Temperature Scaling
    """
    temperature = 0.5
    scaled_logprobs = np.array(logprobs) / temperature
    probabilities = np.exp(scaled_logprobs)
    probabilities = probabilities / np.sum(probabilities)
    scaled_logprobs_norm = np.log(probabilities + 1e-10)
    return -np.sum(probabilities * scaled_logprobs_norm)
