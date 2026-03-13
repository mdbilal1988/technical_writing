import numpy as np

def calculate_entropy(logprobs):
    """
    SOTA WINNER (Phase 2): The "Abyss" Polynomial Penalty
    """
    probs = np.exp(logprobs)
    base = -np.sum(probs * logprobs)

    # For every logprob that goes below a strict threshold (-0.9), cube the distance
    penalty = 0
    for lp in logprobs:
        if lp < -0.9:
            penalty += abs(lp + 0.9)**3 * 50

    return base + penalty
