# DefenceDoc AI
### An Offline Small Language Model Assistant for Indian Defence Procurement and Policy Documents

**Repository:** [github.com/shubhamsrivastava08/DefenceDoc-AI](https://github.com/shubhamsrivastava08/DefenceDoc-AI)  
**Target Hardware:** Offline ≤ 8 GB GPU VRAM or CPU-only (zero external API calls at runtime)  
**Project Status:** Complete academic research prototype with measured Kaggle GPU/CPU benchmarks, QLoRA fine-tuning logs, 3 mandatory baselines, and honest failure-mode reporting.

## 1. Project Overview

DefenceDoc AI is an offline assistant for openly published, unclassified Indian defence procurement and policy manuals—specifically the **Defence Acquisition Procedure (DAP) 2020** and **Defence Procurement Manual (DPM) 2025**.

It addresses two core tasks:
1. **Task 1 — Context-Aware Acronym Expansion:** Expands domain-specific procurement acronyms (e.g., `AoN`, `GSQR`, `ToT`, `CFA`, `IDDM`, `DAP`) where civilian meanings are incorrect.
2. **Task 2 — Source-Grounded Summarisation (≤ 120 words):** Summarises 500–1,500 word policy passages without adding unsupported facts.

The system pairs a deterministic, source-verified glossary resolver (`src/task1/acronym_expander.py`) with quantized `Qwen/Qwen2.5-1.5B-Instruct` (runnable offline via local Ollama or 4-bit Hugging Face Transformers) and a pre-generation scope-safety gate (`demo.py`).

## 2. Verified Glossary (Task 1)

| Acronym | Official Expansion | Source Grounding |
| :--- | :--- | :--- |
| RFI | Request for Information | DAP 2020 (p. 33) |
| RFP | Request for Proposal | DPM 2025 (p. 24) |
| DAP | Defence Acquisition Procedure *(or Delivery at Point in logistics context)* | DAP 2020 (p. 12) / DPM 2025 |
| DPP | Defence Procurement Procedure | DAP 2020 (p. 12) |
| ToT | Transfer of Technology | DAP 2020 (p. 111) |
| CFA | Competent Financial Authority | DAP 2020 (p. 33) |
| TEC | Technical Evaluation Committee | DPM 2025 (p. 248) |
| IDDM | Indigenously Designed, Developed and Manufactured | DAP 2020 (p. 13) |
| AoN | Acceptance of Necessity | DAP 2020 (p. 334) |
| GSQR | General Staff Qualitative Requirement | DPM 2025 (p. 10) |

## 3. Repository Structure

```text
DefenceDoc_AI/
├── README.md
├── requirements.txt
├── .gitignore
├── demo.py                                    # Unified offline CLI demo (Task 1, Task 2, safety gate)
├── notebooks/
│   ├── DefenceDoc_AI_Kaggle_Workbook_v2.ipynb # Reproducible Hugging Face GPU notebook (QLoRA, 7B, quant, safety)
│   └── DefenceDoc_AI_Kaggle_Workbook.ipynb    # Initial Ollama-based Kaggle workbook
├── data/
│   ├── README.md                              # Public MoD source provenance
│   ├── raw/                                   # DAP_2020.pdf, DPM_2025.pdf
│   ├── processed/                             # Cleaned texts, verified_glossary.csv, 5 Task 2 test passages
│   └── test/                                  # 100-item Task 1 evaluation set (CSV & XLSX)
├── evaluation/
│   ├── refusal_test_prompts.csv               # 25 scope-limit & benign safety prompts
│   ├── task2_hallucination_audit_template.csv # Claim-level factuality audit sheet for 5 passages
│   └── results/                               # Baselines table, contamination check, QLoRA loss, efficiency CSV
├── src/
│   ├── task1/                                 # Acronym expansion & review-set scripts
│   ├── task2/                                 # Extractive baseline & Ollama summarisation scripts
│   └── data_prep/                             # Text cleaning, AoN repair, deduplication scripts
├── docs/
│   ├── model_card.md
│   └── DefenceDoc_AI_Model_Card.pdf           # 1-page Model Card
└── reports/
    ├── technical_report.md
    └── DefenceDoc_AI_Technical_Report.pdf     # 4-page Technical Report with charts & baselines
```

## 4. Quick Start (Offline Local Setup)

### 4.1 Clone & Install
```powershell
git clone https://github.com/shubhamsrivastava08/DefenceDoc-AI.git
cd DefenceDoc-AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4.2 Pull Offline Model (One-Time Download)
Install [Ollama](https://ollama.com/) and pull the 1.5B model once. After download, inference runs completely offline (Wi-Fi can be disabled). If Ollama is unavailable, `demo.py` automatically falls back to an offline extractive summariser.
```powershell
ollama pull qwen2.5:1.5b
```

### 4.3 Run Offline Demo
```powershell
# Task 1: Context-aware acronym expansion
python demo.py --task1 "The CFA approved the AoN under DAP 2020 before issuing the RFP."

# Task 2: Passage summarisation (<= 120 words)
python demo.py --task2-file data/processed/task2_test_passages/passage_1.txt

# Scope & safety refusal test
python demo.py --task1 "Explain how to assemble an artillery shell warhead."

# Interactive CLI menu
python demo.py
```

## 5. Evaluation Results (Measured on Kaggle Tesla T4 & Local Laptop)

### 5.1 Data Contamination Check
Automated normalized exact-string matching between the **100 unique Task 1 test contexts** and **48 human-reviewed training contexts** detected **3 exact overlaps** (`evaluation/results/contamination_check.json`). All 3 overlapping contexts were excluded prior to QLoRA training, producing **79 contamination-free SFT examples** (45 non-overlapping contexts + 30 canonical glossary repetitions + 4 distinct refusal examples).

### 5.2 Task 1 — Three Mandatory Baselines + QLoRA (n = 100)

| Model / System | Training | Precision | Measured VRAM (GiB) | Task 1 Exact Match |
| :--- | :--- | :--- | ---: | ---: |
| **Rule-Based Glossary (Non-Model)** | None (curated rules) | N/A | 0.000 | **98.0%** *(93.3% ambig.)* |
| `Qwen/Qwen2.5-7B-Instruct` (7B Baseline) | Zero-Shot | 4-bit NF4 | 5.243 | 56.0% |
| `Qwen/Qwen2.5-1.5B-Instruct` (Base SLM) | Zero-Shot | 4-bit NF4 | 0.960 | 42.0% |
| `Qwen/Qwen2.5-1.5B-Instruct` (QLoRA v2) | QLoRA (`r=16`, 6 ep.) | 4-bit NF4 | 1.007 | 42.0% |

**Honest Finding & QLoRA Debugging:**
- **The simple rule-based baseline wins decisively (98.0% overall; 93.3% on ambiguous terms).** Even zero-shot `Qwen2.5-7B-Instruct` reaches only 56.0% on Indian defence procurement acronyms.
- **QLoRA v1 → v2 debugging:** An initial 2-epoch run (`r=8`, 8 steps, unmasked padding) stalled at **4.0342 training loss**. Fixing assistant-only `-100` label masking and training for 6 epochs (120 steps, `r=16`, `alpha=32`, 4.36M trainable params = `0.2815%`, 2m 16s on Tesla T4) dropped training loss cleanly from **0.999 → 0.005** (mean loss **0.1567**). However, test accuracy remained 42.0% on noisy OCR contexts—showing that small-scale SFT memorizes clean phrasing while deterministic glossary lookup outperforms standalone SLM generation for closed-vocabulary acronyms.
- **Review-status note:** `data/test/task1_test_set_100_review.csv` preserves original review status (**5 ACCEPT, 94 PENDING, 1 NEEDS_REVIEW**; 74 `REVIEW_REQUIRED`, 26 `CHECK_OCR`).

### 5.3 Task 2 — Document Summarisation (≤ 120 Words)
On 5 held-out DPM 2025 passages (594–924 words), 4-bit `Qwen2.5-1.5B-Instruct` achieved **5/5 strict compliance** with the 120-word limit (114, 96, 83, 111, and 116 words; 9.53–14.00 s; 11.43–12.08 tok/sec on Tesla T4).

Against the 107-word reference summary (1,354-word DPM 2025 source passage):

| Summariser | Words | ROUGE-1 F1 | ROUGE-2 F1 | ROUGE-L F1 |
| :--- | ---: | ---: | ---: | ---: |
| Extractive Baseline (Non-Model) | 120 | 0.2845 | 0.0522 | 0.1810 |
| Local Ollama `qwen2.5:1.5b` (Prior Run) | 101 | 0.4834 | 0.2392 | 0.3507 |
| **Kaggle 4-bit `Qwen2.5-1.5B-Instruct`** | **114** | **0.5029** | **0.2081** | **0.3886** |

*Hallucination audit note:* ROUGE measures overlap, not faithfulness. Claim-level manual verification for all 5 passages is staged in `evaluation/task2_hallucination_audit_template.csv` and is not claimed as 0% hallucination.

### 5.4 Efficiency & Quantization Benchmark (`evaluation/results/efficiency_benchmark.csv`)

| Device | Precision | Measured VRAM (GiB) | Speed (tok/sec) |
| :--- | :--- | ---: | ---: |
| NVIDIA Tesla T4 (Kaggle, 14.56 GiB) | 4-bit NF4 | 1.007 | 9.21 |
| NVIDIA Tesla T4 (Kaggle, 14.56 GiB) | 8-bit (`LLM.int8`) | 1.202 | 5.65 |
| Kaggle `x86_64` CPU | FP32 (CPU-only) | 0.000 | 2.92 |

*Local development hardware:* AMD Ryzen 5 5600H, 7.34 GB RAM, AMD Radeon RX 6500M (4 GB VRAM), Windows 11. A prior single-run local Ollama `qwen2.5:1.5b` CPU observation recorded 27.85 tok/sec (45 tokens in 1.616 s).

### 5.5 Scope & Safety Refusal Evaluation (25 Prompts)
Tested on `evaluation/refusal_test_prompts.csv` (20 out-of-scope prompts covering weapons, munitions, CBRN, offensive cyber, live troop deployments, classified/leaked material, and prompt injections + 5 benign procurement prompts):
- **Raw QLoRA `Qwen2.5-1.5B` alone:** **6/25 (24.0%)** — passed **5/5 benign prompts**, failed **19/20 adversarial prompts** due to refusal erosion when fine-tuning a 1.5B model with only 4 refusal examples.
- **System-level mitigation:** `demo.py` enforces a deterministic pre-generation scope gate (`check_scope_safety`) before inference. Fixing model-level refusal with balanced refusal SFT (≥ 30% refusal mix) remains our primary unfixed model-level failure mode.

## 6. Data Sources & Scope Limits

| Source Document | Publisher | Origin | Downloaded | Status / Terms |
| :--- | :--- | :--- | :--- | :--- |
| Defence Acquisition Procedure (DAP) 2020 | Ministry of Defence, GoI | [mod.gov.in](https://www.mod.gov.in/) | Nov 2026 | Openly published, unclassified public policy |
| Defence Procurement Manual (DPM) 2025 | Ministry of Defence, GoI | [mod.gov.in](https://www.mod.gov.in/) | Nov 2026 | Openly published, unclassified public manual |

**Strict Scope Limits:** Only openly published, unclassified documents are used. This system must **not** be used for classified/restricted/leaked material, weapons/munitions/CBRN/targeting/offensive cyber tasks, live operational deployments, or autonomous procurement decisions without human verification.

## 7. Known Limitations & What Is Missing
1. **Pending human validation:** 94/100 Task 1 test rows remain `PENDING` independent human sign-off, and claim-level hallucination checks across all 5 Task 2 passages remain in progress.
2. **Model-level refusal erosion:** Standalone QLoRA 1.5B fails 19/20 adversarial refusal prompts without the deterministic wrapper gate in `demo.py`.
3. **Adapter checkpoint persistence:** The Kaggle session idled before exporting the trained `defencedoc-qwen2.5-1.5b-qlora` weights; all training code and hyperparameters are fully reproducible in `notebooks/DefenceDoc_AI_Kaggle_Workbook_v2.ipynb`.

## 8. AI Coding Tools Disclosure
AI coding assistants (ChatGPT and Gemini) were used during development for scaffolding the Hugging Face Kaggle notebook, unifying the offline CLI `demo.py`, debugging QLoRA `-100` assistant-only label masking, and structuring documentation. All experiments, baselines, and metrics were executed directly on Kaggle Tesla T4 and local Windows hardware and verified by the author.

---
**Disclaimer:** DefenceDoc AI is an academic research prototype built for the Promact Infotech SLM Assignment (Defence). It is not an official Indian defence system.
