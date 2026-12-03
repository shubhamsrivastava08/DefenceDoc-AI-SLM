# DefenceDoc AI

### An Offline Small Language Model Assistant for Indian Defence Procurement and Policy Documents

**Repository:** [DefenceDoc-AI-SLM](https://github.com/shubhamsrivastava08/DefenceDoc-AI-SLM)

**Project:** Promact Infotech SLM Assignment – Defence Domain

**Core Model:** Qwen2.5-1.5B-Instruct

**Execution:** Local Ollama / Hugging Face Transformers

**Experimentation:** Kaggle Tesla T4 GPU and CPU

---

## 1. Project Overview

DefenceDoc AI is an academic research prototype designed to assist with understanding openly published, unclassified Indian defence procurement and policy documents.

The project focuses on two major documents:

- Defence Acquisition Procedure (DAP) 2020
- Defence Procurement Manual (DPM) 2025

It addresses two core problems:

1. **Context-Aware Acronym Expansion:** Identifying and expanding defence procurement terminology using a source-verified glossary.
2. **Source-Grounded Summarisation:** Producing concise summaries of policy passages while keeping the output grounded in the original source.

The system combines deterministic glossary resolution, Small Language Model inference, document processing, and a scope-safety mechanism.

## 2. Project Objectives

- Build an offline-capable AI assistant for defence policy documents.
- Handle domain-specific acronyms accurately.
- Generate summaries within a 120-word limit.
- Explore Small Language Models on resource-constrained hardware.
- Experiment with quantization and QLoRA fine-tuning.
- Compare model-based approaches with deterministic and extractive baselines.
- Evaluate performance, efficiency, and safety limitations.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Language Models | Qwen2.5-1.5B-Instruct, Qwen2.5-7B-Instruct |
| Model Framework | Hugging Face Transformers |
| Fine-tuning | PEFT, QLoRA |
| Quantization | BitsAndBytes, 4-bit NF4 |
| Local Inference | Ollama |
| Experimentation | Kaggle Notebooks |
| GPU | NVIDIA Tesla T4 |
| Data Processing | Pandas, PyMuPDF, PyPDF |
| Evaluation | ROUGE, Exact Match |
| Data Storage | CSV, JSON, TXT, PDF, XLSX |
| Development | VS Code, Windows, Python virtual environment |

## 4. AI Tools and Development Assistance

The project involved several AI tools and platforms, each serving a different purpose.

### 4.1 ChatGPT

ChatGPT was used as a development assistant for:

- Structuring and scaffolding the Hugging Face Kaggle notebook.
- Supporting the implementation of the unified offline CLI.
- Debugging QLoRA assistant-only label masking using `-100`.
- Improving project documentation and technical explanations.
- Assisting with code organization and troubleshooting.

### 4.2 Google Gemini

Gemini was also used as an AI development assistant during the project.

Its use should be understood as development support, not as a runtime dependency of the final application.

### 4.3 Kaggle

Kaggle provided the cloud experimentation environment.

It was used for:

- Running Hugging Face model experiments.
- Accessing NVIDIA Tesla T4 GPU resources.
- Testing 4-bit and 8-bit quantization.
- Experimenting with QLoRA fine-tuning.
- Measuring GPU memory usage and inference speed.
- Running CPU-only benchmarks.
- Comparing model performance against baseline approaches.

The project includes reproducible notebooks:

- `DefenceDoc_AI_Kaggle_Workbook.ipynb`
- `DefenceDoc_AI_Kaggle_Workbook_v2.ipynb`

### 4.4 Ollama

Ollama was used to execute the Qwen2.5-1.5B model locally.

It supports:

- Local model management.
- Offline text generation after model download.
- Local summarisation.
- Testing without external inference APIs.

The application can use a locally installed Ollama model. An extractive summarisation fallback is also available when Ollama is unavailable.

**Important:** ChatGPT and Gemini were used during development. They are not required to run the final application.

## 5. System Architecture

The application contains two primary processing tasks.

### Task 1: Context-Aware Acronym Expansion

The system identifies domain-specific acronyms and resolves their meanings using a verified glossary and surrounding context.

Examples:

| Acronym | Expansion |
|---|---|
| AoN | Acceptance of Necessity |
| GSQR | General Staff Qualitative Requirement |
| ToT | Transfer of Technology |
| CFA | Competent Financial Authority |
| IDDM | Indigenously Designed, Developed and Manufactured |
| RFI | Request for Information |
| RFP | Request for Proposal |
| TEC | Technical Evaluation Committee |

The deterministic glossary resolver is implemented in:

`src/task1/acronym_expander.py`

### Task 2: Source-Grounded Summarisation

The summarisation system processes policy passages and generates summaries of no more than 120 words.

The implementation supports:

- Local Ollama inference.
- Hugging Face model experimentation.
- Extractive summarisation baseline.
- ROUGE-based evaluation.

## 6. Model Development and Experimentation

The project explored Qwen2.5 models in different configurations.

| Model | Experiment |
|---|---|
| Qwen2.5-1.5B-Instruct | Zero-shot baseline |
| Qwen2.5-7B-Instruct | Larger-model baseline |
| Qwen2.5-1.5B-Instruct | QLoRA fine-tuning |
| Qwen2.5-1.5B via Ollama | Local inference |

### QLoRA Experiment

The QLoRA v2 experiment used:

- 4-bit NF4 quantization.
- Rank: 16.
- Alpha: 32.
- Training epochs: 6.
- Training steps: 120.
- Trainable parameters: approximately 4.36 million.
- Trainable parameter percentage: 0.2815%.

The experiment was executed on Kaggle Tesla T4 hardware.

The training loss decreased from 0.999 to 0.005, but Task 1 test accuracy remained 42%.

The trained adapter checkpoint was not exported before the Kaggle session ended. The training notebook and experiment configuration are retained for reproducibility.

## 7. Evaluation and Results

The project includes three mandatory baselines and QLoRA evaluation.

### Task 1 Results

| System | Exact Match |
|---|---:|
| Rule-Based Glossary | 98.0% |
| Qwen2.5-7B Zero-Shot | 56.0% |
| Qwen2.5-1.5B Zero-Shot | 42.0% |
| Qwen2.5-1.5B QLoRA v2 | 42.0% |

The deterministic glossary outperformed standalone SLM generation for the evaluated closed-vocabulary acronym task.

### Task 2 Results

On the evaluated held-out passages, the Kaggle 4-bit model achieved 5/5 compliance with the 120-word limit.

| Summariser | ROUGE-1 F1 | ROUGE-2 F1 | ROUGE-L F1 |
|---|---:|---:|---:|
| Extractive Baseline | 0.2845 | 0.0522 | 0.1810 |
| Local Ollama | 0.4834 | 0.2392 | 0.3507 |
| Kaggle 4-bit Qwen2.5-1.5B | 0.5029 | 0.2081 | 0.3886 |

ROUGE scores measure textual overlap and do not independently establish factual faithfulness.

### Hardware Efficiency

| Environment | Configuration | VRAM | Speed |
|---|---|---:|---:|
| Kaggle Tesla T4 | 4-bit NF4 | 1.007 GiB | 9.21 tok/sec |
| Kaggle Tesla T4 | 8-bit | 1.202 GiB | 5.65 tok/sec |
| Kaggle CPU | FP32 | 0 GiB | 2.92 tok/sec |

These are measured experimental results, not universal performance guarantees.

## 8. Repository Structure

```text
DefenceDoc-AI-SLM/
│
├── README.md
├── .gitignore
│
└── DefenceDoc_AI/
    ├── chat.py
    ├── demo.py
    ├── readme.md
    ├── requirements.txt
    │
    ├── data/
    │   ├── raw/
    │   ├── processed/
    │   └── test/
    │
    ├── notebooks/
    │   ├── DefenceDoc_AI_Kaggle_Workbook.ipynb
    │   └── DefenceDoc_AI_Kaggle_Workbook_v2.ipynb
    │
    ├── src/
    │   ├── task1/
    │   ├── task2/
    │   └── data_prep/
    │
    ├── evaluation/
    │   └── results/
    │
    ├── docs/
    │   └── model_card.md
    │
    └── reports/
        └── technical_report.md
```

## 9. Installation and Local Execution

### Requirements

- Python 3.10 or later, subject to dependency compatibility.
- Windows, Linux, or another supported Python environment.
- Ollama for local model inference.
- Sufficient RAM and storage for the selected model.

### Clone the Repository

```bash
git clone https://github.com/shubhamsrivastava08/DefenceDoc-AI-SLM.git
cd DefenceDoc-AI-SLM/DefenceDoc_AI
```

### Create Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

### Download the Local Model

Install Ollama and run:

```bash
ollama pull qwen2.5:1.5b
```

### Run the Application

```bash
python demo.py
```

For the interactive chat interface:

```bash
python chat.py
```

Task-specific commands and options are documented in the application scripts.

## 10. Safety and Scope Limitations

The system is designed exclusively for openly published, unclassified defence procurement and policy documents.

It must not be used for:

- Classified or restricted information.
- Weapons, munitions, or CBRN instructions.
- Targeting or offensive cyber operations.
- Live operational deployments.
- Autonomous procurement decisions without human verification.

A deterministic pre-generation safety gate is implemented in `demo.py`.

The raw QLoRA model exhibited refusal erosion in testing, which remains an important limitation.

## 11. Known Limitations

1. Independent human validation is still pending for 94 of 100 Task 1 test rows.
2. Claim-level factuality audits for the five Task 2 passages remain in progress.
3. The QLoRA adapter checkpoint was not exported from the Kaggle session.
4. Standalone QLoRA refusal performance requires further improvement.
5. Small-scale fine-tuning did not improve Task 1 accuracy over the base model.

## 12. Future Scope

- Improve domain-specific acronym disambiguation.
- Increase independently human-validated evaluation data.
- Improve factual consistency in generated summaries.
- Export and package the trained QLoRA adapter.
- Improve model-level safety through balanced refusal training.
- Add document upload and PDF-based question answering.
- Develop a more accessible user interface.
- Expand evaluation across additional public policy documents.

## 13. Academic Disclosure and Contributions

This project was developed as an academic research prototype for the Promact Infotech SLM Assignment in the defence domain.

ChatGPT and Google Gemini were used as development assistants for selected coding, debugging, notebook scaffolding, and documentation tasks.

Kaggle was used for model experimentation and benchmarking. Ollama was used for local model inference.

The author performed the experiments, maintained the project implementation, and reviewed the reported evaluation results.

## 14. Disclaimer

DefenceDoc AI is an independent academic research prototype. It is not an official Indian Ministry of Defence system and is not affiliated with or endorsed by the Government of India.

Only openly published, unclassified source documents are considered.

---

**Repository:** https://github.com/shubhamsrivastava08/DefenceDoc-AI-SLM
