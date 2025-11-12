#!/usr/bin/env python3
"""
prompt_test_lab.py
A minimal but extensible framework to benchmark prompt variants.
Compatible with OpenAI, Anthropic, Azure, or any model with a
simple .create() / .completions() endpoint.

Author: Zubair Shah
"""

import json, csv, time, os, random
from datetime import datetime
from typing import List, Dict

import openai          # pip install openai>=1.0
import pandas as pd    # pip install pandas
import tenacity        # pip install tenacity
from dotenv import load_dotenv  # pip install python-dotenv

load_dotenv()

# ------------------------------------------------------
# 0. CONFIGURATION ––––––––––––––––––––––––––––––––––––
# ------------------------------------------------------
TASK_SPEC = {
    "task_name": "Summarise scientific abstracts for a high-school audience",
    "test_docs": [
        {"id": 1,
         "input": "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and energy in the form of sugar."},
        {"id": 2,
         "input": "A new CRISPR variant, CRISPR-Cas13d, targets RNA with high specificity, enabling transient gene knockdown without altering DNA."}
    ]
}

PROMPT_VARIANTS = [
    {"version": "v1.0", "prompt": "Summarise the following text:\n\n{text}",
     "model": "gpt-4o-mini", "temperature": 0.7},
    {"version": "v1.1", "prompt": "Summarise the following text for a 14-year-old:\n\n{text}",
     "model": "gpt-4o-mini", "temperature": 0.7},
    {"version": "v1.2", "prompt": "You are a friendly science teacher. Explain in two sentences:\n\n{text}",
     "model": "gpt-4o-mini", "temperature": 0.9},
]

OUTPUT_CSV = "prompt_test_results.csv"

# ------------------------------------------------------
# 1. MODEL CLIENT –––––––––––––––––––––––––––––––––––––
# ------------------------------------------------------
openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@tenacity.retry(wait=tenacity.wait_exponential(multiplier=1, min=4, max=60),
                stop=tenacity.stop_after_attempt(5))
def call_llm(prompt: str, model: str, temperature: float) -> str:
    """Unified LLM call. Swap for Anthropic, HuggingFace, etc."""
    response = openai_client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=150,
    )
    return response.choices[0].message.content.strip()

# ------------------------------------------------------
# 2. EVALUATION METRICS ––––––––––––––––––––––––––––––––
# ------------------------------------------------------
def metric_length(output: str) -> int:
    return len(output.split())

def metric_contains_numbers(output: str) -> bool:
    return any(char.isdigit() for char in output)

def evaluate(output: str) -> Dict:
    """Return dict of computed metrics."""
    return {
        "length_tokens": metric_length(output),
        "has_numbers": metric_contains_numbers(output),
        # Add ROUGE, BERTScore, etc. here
    }

# ------------------------------------------------------
# 3. RUN EXPERIMENT ––––––––––––––––––––––––––––––––––––
# ------------------------------------------------------
results: List[Dict] = []

for variant in PROMPT_VARIANTS:
    for doc in TASK_SPEC["test_docs"]:
        prompt_filled = variant["prompt"].format(text=doc["input"])
        t0 = time.time()
        output = call_llm(prompt_filled, variant["model"], variant["temperature"])
        latency = time.time() - t0
        evals = evaluate(output)

        results.append({
            "timestamp": datetime.now(datetime.UTC).isoformat(),
            "task_name": TASK_SPEC["task_name"],
            "prompt_version": variant["version"],
            "model": variant["model"],
            "temperature": variant["temperature"],
            "test_doc_id": doc["id"],
            "output": output.replace("\n", "\\n"),
            "latency_sec": round(latency, 2),
            **evals,
        })

# ------------------------------------------------------
# 4. SAVE RESULTS –––––––––––––––––––––––––––––––––––––
# ------------------------------------------------------
df = pd.DataFrame(results)
df.to_csv(OUTPUT_CSV, index=False)
print(f"✅ Results saved to {OUTPUT_CSV}  (n={len(df)})")
print(df.head())

# Optional: pretty console table
print("\n=== Prompt Comparison (mean values) ===")
summary = df.groupby("prompt_version").agg({
    "length_tokens": "mean",
    "latency_sec": "mean",
    "has_numbers": "mean"
}).round(2)
print(summary.to_string())