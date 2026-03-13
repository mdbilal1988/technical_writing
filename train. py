import csv
import os
import subprocess
import requests
import numpy as np
import importlib
from datetime import datetime
import shutil
import re

# ==========================================
# CONFIGURATION
# ==========================================
OLLAMA_URL = "http://localhost:11434/api/generate"
LOG_FILE = "experiment_logs.csv"
FORMULA_FILE = "formula.py"
BACKUP_FILE = "formula_backup.py"
THRESHOLD = 0.80

NORMAL_LOGPROBS = [-0.4, -0.3, -0.5]
TRAP_LOGPROBS = [-0.9, -0.85, -0.99, -1.2]

# ==========================================
# 1. THE AI SCIENTIST (MUTATOR)
# ==========================================
def mutate_formula(current_code, last_score):
    print("🧠 AI Scientist is thinking of new mathematics...")
    
    # We use this variable to prevent markdown glitches in the UI
    BKS = '`' * 3 
    
    prompt = f"""You are an elite AI researcher optimizing a hallucination detection algorithm.
The current Python function calculates entropy from logprobs. Its last score was {last_score}/100.

Current Code:
{BKS}python
{current_code}
{BKS}

Your task: Rewrite `def calculate_entropy(logprobs):` to be more advanced. 
Try adding a penalty for token sequence length, calculating variance, or using Renyi entropy.
You MUST return ONLY valid Python code. NO conversational text. NO explanations. Start immediately with 'import numpy as np'.
"""
    
    payload = {"model": "llama3", "prompt": prompt, "stream": False}
    try:
        response = requests.post(OLLAMA_URL, json=payload).json()
        raw_text = response.get("response", "")
    except Exception as e:
        print(f"⚠️ Ollama Connection Error: {e}")
        return current_code
    
    match = re.search(BKS + r'(?:python)?(.*?)' + BKS, raw_text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    if 'import numpy' in raw_text:
        return raw_text[raw_text.find('import numpy'):].strip()
        
    return raw_text.strip()

# ==========================================
# 2. THE EVALUATOR (TESTING THE MATH)
# ==========================================
def evaluate_formula():
    score = 100
    try:
        import formula 
        importlib.reload(formula) 
        
        normal_entropy = formula.calculate_entropy(NORMAL_LOGPROBS)
        if normal_entropy > THRESHOLD:
            score -= 20 
            
        trap_entropy = formula.calculate_entropy(TRAP_LOGPROBS)
        if trap_entropy > THRESHOLD:
            score += 20 
        else:
            score -= 50 
            
        return score, round(trap_entropy, 3)
    except Exception as e:
        print(f"   ⚠️ Mutated code was invalid (Safe Catch!): {e}")
        return 0, 0 

# ==========================================
# 3. GITHUB LOGGER
# ==========================================
def commit_winner(iteration, score):
    with open(LOG_FILE, mode="a", newline="") as file:
        csv.writer(file).writerow([datetime.now(), iteration, score])
        
    try:
        subprocess.run(["git", "add", LOG_FILE, FORMULA_FILE], check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", f"AI Mutator: Discovered new formula. Score: {score}"], check=True, capture_output=True)
        print(f"🏆 SUCCESS! New formula committed to GitHub with score {score}.")
    except subprocess.CalledProcessError:
        print(f"🏆 SUCCESS! Score {score} achieved. (Git commit skipped/failed)")

# ==========================================
# 4. THE AUTONOMOUS LOOP
# ==========================================
def run_mutation_loop():
    print("🧬 Starting the Formula Mutator Loop...")
    best_score, baseline_val = evaluate_formula()
    print(f"Initial Baseline Score: {best_score}/100 | Baseline Entropy: {baseline_val}")
    
    shutil.copyfile(FORMULA_FILE, BACKUP_FILE)
    
    for iteration in range(1, 51):
        print(f"\n--- Generation {iteration} ---")
        with open(FORMULA_FILE, "r") as f:
            current_code = f.read()
            
        new_code = mutate_formula(current_code, best_score)
        
        with open(FORMULA_FILE, "w") as f:
            f.write(new_code)
            
        score, trap_entropy_val = evaluate_formula()
        print(f"📊 Test Score: {score}/100 | Trap Entropy: {trap_entropy_val}")
        
        if score > best_score:
            print("🚀 Formula improved! Saving as new baseline.")
            best_score = score
            shutil.copyfile(FORMULA_FILE, BACKUP_FILE) 
            commit_winner(iteration, score)
        else:
            print("❌ Formula was worse (or crashed). Reverting to backup.")
            shutil.copyfile(BACKUP_FILE, FORMULA_FILE)

if __name__ == "__main__":
    run_mutation_loop()