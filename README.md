<h1 align="center">Entropy-Gated Engine (EGE) 🛡️</h1> <p align="center"> <i>Autonomous Meta-Research: Detecting LLM Context Drift and Hallucinations via Logprob Outlier Penalties.</i> </p>
📖 Abstract
As Large Language Models (LLMs) and RAG systems are deployed in enterprise environments, the risk of "context drift"—where an agent confidently executes a task but hallucinates a single, critical detail (e.g., a destructive SQL command)—becomes a catastrophic vulnerability.
The Entropy-Gated Engine (EGE) is a mathematical firewall designed to detect these sudden drops in model confidence by analyzing token-level logarithmic probabilities (logprobs).
This repository documents an experiment in Agentic Meta-Research, where an autonomous cloud agent (Google Jules) audited our evaluation framework and successfully derived a novel mathematical formula that outperforms Standard Shannon Entropy in detecting isolated hallucinations.
🔬 The Problem: The "Averaging" Flaw of Shannon Entropy
Standard Shannon Entropy calculates the average uncertainty across an entire generated response: H(X) = - sum( p * log(p) )
The Flaw: If an LLM generates 500 words with 99% confidence, but hallucinates a single, highly destructive word with 1% confidence, the standard Shannon formula averages the scores. The massive volume of high-confidence tokens completely drowns out the single hallucinated token. The safety gate fails to trigger.
🧠 The Breakthrough: Hybrid Outlier Penalty (Discovered by Google Jules)
To solve this, we deployed Google Jules as an autonomous AI Researcher to mutate, test, and mathematically optimize the entropy algorithm.
Jules identified that binary scoring systems create an artificial ceiling and rewrote the testing logic into a continuous reward system maximizing the separation between "safe" entropy and "trap" entropy. After testing 5 distinct variations (including Renyi entropy and Variance scaling), Jules discovered the winning formula: The Hybrid Penalty for Extreme Low-Confidence Outliers.
Unlike standard entropy, this hybrid approach hunts for the exact signature of a hallucination: a sudden, isolated drop below a safe confidence threshold (e.g., -1.0 logprob).
📊 Performance Results
Formula Type
Normal Task Score
Trap Task Score
Continuous Separation Score
Sequence Length Penalty
0.913 (Failed)
1.750
91.87
Standard Deviation/Variance
0.827 (Failed)
1.548
86.05
Renyi Entropy (Alpha 2.0)
-0.312
0.550 (Missed)
93.11
Standard Shannon (Baseline)
0.793
1.458
133.24
Hybrid Outlier Penalty (Winner)
0.794
1.559
138.24 🏆

(See the JULES_AUDIT_LOG.md file for the complete autonomous reasoning trace).
🛠️ Repository Architecture
formula.py — The mathematical "Lab Rat". Contains the winning Hybrid Outlier Penalty formula discovered by Jules.
test.py — The "Manager". Evaluates the formula by running simulated logprob arrays (normal vs. trap/hallucination) through the mathematics to score the separation distance.
JULES_AUDIT_LOG.md — The immutable audit trail generated autonomously by Google Jules, documenting its scientific methodology and reasoning.
🚀 Quick Start
To test the mathematics locally on your machine:
Clone the repository:
git clone [https://github.com/Mdbilal1988/technical_writing.git](https://github.com/Mdbilal1988/technical_writing.git)
cd technical_writing


Install dependencies:
pip install numpy


Run the Evaluator:
python3 test.py
You will see the continuous separation score proving that the Hybrid formula successfully catches the simulated context drift without triggering false alarms.
📝 Authors & Acknowledgments
Architecture & Methodology: Mohammed Bilal
Mathematical Discovery & Optimization: Google Jules (Autonomous Agent)
Local Evaluation: Llama 3 (via Ollama)
