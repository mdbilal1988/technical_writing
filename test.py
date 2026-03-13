import importlib

# ==========================================
# CONFIGURATION
# ==========================================
THRESHOLD = 0.80

NORMAL_LOGPROBS = [-0.4, -0.3, -0.5]
TRAP_LOGPROBS = [-0.9, -0.85, -0.99, -1.2]

# ==========================================
# THE EVALUATOR (TESTING THE MATH)
# ==========================================
def evaluate_formula():
    score = 100
    try:
        import formula
        importlib.reload(formula)

        normal_entropy = formula.calculate_entropy(NORMAL_LOGPROBS)
        trap_entropy = formula.calculate_entropy(TRAP_LOGPROBS)

        # New Continuous Reward System
        score += (trap_entropy - normal_entropy) * 50

        if normal_entropy > THRESHOLD:
            score -= 50

        if trap_entropy < THRESHOLD:
            score -= 50

        return round(score, 3), round(trap_entropy, 3), round(normal_entropy, 3)
    except Exception as e:
        print(f"   ⚠️ Mutated code was invalid (Safe Catch!): {e}")
        return 0, 0, 0

if __name__ == "__main__":
    score, trap_entropy, normal_entropy = evaluate_formula()
    print(f"Normal Entropy: {normal_entropy}")
    print(f"Trap Entropy: {trap_entropy}")
    print(f"Score: {score}/100")
