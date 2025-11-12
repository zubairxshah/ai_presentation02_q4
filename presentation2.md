---
marp: true
theme: default
class: invert
paginate: true
header: 'Fundamental → Advanced Prompting & Mixture-of-Experts'
footer: 'AI Systems Course – 2025'
---

# **Fundamental Prompting Techniques**  
## **Advanced Strategies & Mixture-of-Experts**  
*A Systematic View on Eliciting Knowledge from Large Language Models*

---

## Agenda
1. Why Prompting is **“the new programming”**  
2. Fundamental Prompting Techniques  
3. Advanced Prompting Strategies  
4. Mixture-of-Experts (MoE) – Prompting at Scale  
5. Empirical Evaluation Framework  
6. Take-away Checklist & Future Work  

---

## 1. Prompting ≈ Programming
- **LLM weights are frozen** → behaviour is steered only by input context  
- **Quality ceiling** of a system is often the **prompt** (not the model)  
- **Small lexical changes** ⇒ large output variance (Zhou et al., 2023)  
→ Need *systematic engineering discipline*

---

## 2. Fundamental Techniques (Taxonomy)
| Technique | Core Idea | Typical Template |
|-----------|-----------|------------------|
| **Zero-shot** | Task in natural language only | “Summarise the following: {text}” |
| **One-shot** | Single (I,O) pair | “Input: … Output: … Now do:” |
| **Few-shot** | k exemplars, k≈2-10 | In-context learning (Brown et al.) |
| **Role framing** | Assign persona | “You are a senior security analyst…” |
| **Structured IO** | Enforce schemata | JSON, XML, Markdown tables |

---

## 3. Advanced Strategies
| Strategy | Mechanism | Empirical Gain* |
|----------|-----------|-----------------|
| **Chain-of-Thought (CoT)** | Step-by-step reasoning | +17 % GSM-8K |
| **Self-Consistency** | Sample ≥3 CoT paths, majority vote | +23 % StrategyQA |
| **Tree-of-Thoughts** | Beam-search over reasoning chains | +30 % Game24 |
| **ReAct** | Interleave Thought → Action → Observation | +34 % HotpotQA |
| **Reflexion** | Verbal reinforcement + memory | +91 % HumanEval |
| **Automatic Prompt Engineer (APE)** | LLM proposes & scores prompts | beats human prompts |

*Reported on original papers, GPT-3.5/4 family.

---

## 4. Mixture-of-Experts (MoE) – Concept
- **Sparse activation**: sub-network (“expert”) selected per token  
- **Prompt-level analogy**: route query to *specialised* prompt chain  
- **Hard routing** vs **soft routing** (attention blend)  
- **Example architecture**:  
  Prompt-Router → Expert-1 (Math)  
                → Expert-2 (Code)  
                → Expert-3 (Creative Writing)  
  → Merge & synthesise final answer

---

## 5. Empirical Evaluation Framework
**Goal**: Quantify how *prompt variants* affect **Quality**, **Latency**, **Cost**  
**Process**:  
1. Define **task specification** (e.g., summarisation)  
2. Create **parameterised prompt versions** (tone, length, exemplars, temp)  
3. Run **batch inference** across models & hyper-params  
4. Auto-score with **metrics** (ROUGE, BERTScore, human Likert)  
5. Populate **comparison table** (CSV + LaTeX)  
6. Commit to repo → **reproducible research artefact**

---

## 6. Take-away Checklist
✅ Always **baseline** with zero-shot before adding complexity  
✅ **Log everything** (prompt, hyper-params, seed, raw outputs)  
✅ Use **statistical tests** (paired bootstrap) not eye-ball  
✅ Cache results → **regression testing** when model updates  
✅ Share **prompt library** + evaluation scripts (MIT licence)  

&gt; “Better prompts beat bigger models.” — *Google Prompting Guide, 2025*

---