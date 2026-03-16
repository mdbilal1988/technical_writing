# Entropy‑Gated Engine (EGE)

Autonomous meta‑research system for detecting LLM context drift and hallucinations using logprob‑based anomaly scoring.

---

## Overview

Large Language Models and RAG systems can suffer from *context drift*: the model performs a task confidently but hallucinates a single critical token that changes the meaning or outcome. Traditional entropy methods fail to identify such isolated anomalies.

The **Entropy‑Gated Engine (EGE)** introduces a mathematical safety mechanism that analyzes token‑level log probabilities to detect abrupt confidence drops. This project documents an agentic meta‑research experiment where an autonomous cloud agent, **Google Jules**, independently derived a new scoring formula that surpasses standard Shannon entropy for hallucination detection.

---

## Why Standard Entropy Fails

Shannon entropy averages uncertainty across the entire token sequence:
H(X) = - Σ p * log(p)

If 99 percent of the tokens are high confidence, a single low‑confidence hallucinated token becomes invisible. This makes Shannon entropy unsuitable for anomaly detection in long sequences.

EGE solves this by focusing on local confidence cliffs instead of global averages.

---

## Hybrid Outlier Penalty

Google Jules evaluated several entropy‑based and variance‑based scoring systems. Binary gating approaches were replaced with a continuous scoring method that maximizes the separation between:

- normal sequences  
- trap sequences containing a single low‑confidence hallucination  

The result was the Hybrid Outlier Penalty, designed to respond strongly to isolated logprob drops, even when the rest of the sequence is high‑confidence.

---

## Performance Results

| Formula Type                     | Normal Score     | Trap Score       | Separation Score |
|----------------------------------|------------------|------------------|------------------|
| Sequence Length Penalty          | 0.913 (Failed)   | 1.750            | 91.87            |
| Standard Deviation / Variance    | 0.827 (Failed)   | 1.548            | 86.05            |
| Rényi Entropy (Alpha 2.0)        | -0.312           | 0.550 (Missed)   | 93.11            |
| Standard Shannon (Baseline)      | 0.793            | 1.458            | 133.24           |
| **Hybrid Outlier Penalty (Winner)** | **0.794**        | **1.559**        | **138.24**       |

The Hybrid Outlier Penalty achieves the strongest separation between safe and trap sequences.

---

## Repository Structure

Entropy-Gate-Engine
├── formula.py
├── test.py
└── README.md

This layout keeps the project intentionally lightweight and focused on the core mathematics of the scoring method.

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/mdbilal1988/Entropy-Gate-Engine.git
cd Entropy-Gate-Engine
```
### 2. Install dependencies

```bash
pip install numpy
```

### 3. Run the evaluator

```bash
python3 test.py
```

The evaluator prints the separation score produced by the Hybrid Outlier Penalty.

# Authors and Acknowledgments
## Architecture and Methodology
Mohammed Bilal
## Mathematical Discovery and Optimization
Google Jules (Autonomous autonomous agent)
## Local Evaluation
Llama 3 via Ollama
