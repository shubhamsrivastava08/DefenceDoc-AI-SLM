# DefenceDoc AI: Technical Report

## 1. Problem and objective
Defence procurement manuals contain specialised terminology, repeated acronyms and lengthy procedural passages. This prototype explores two document-assistance tasks: (1) expanding selected acronyms using a source-grounded glossary and (2) generating concise summaries of procurement text.

## 2. Data and preparation
The archive includes two source documents: Defence Acquisition Procedure (DAP) 2020 and Defence Procurement Manual (DPM) 2025. Extracted and processed text, candidate datasets, review files and audit outputs are retained under `data/`. A curated glossary contains 10 entries with source document and PDF-page references: RFI, RFP, DAP, DPP, ToT, CFA, TEC, IDDM, AoN and GSQR.

The 100-item Task 1 review set preserves the available review decisions: 5 ACCEPT, 94 PENDING and 1 NEEDS_REVIEW. PENDING records are not independently validated. The quality audit flags 74 items REVIEW_REQUIRED and 26 CHECK_OCR. A near-duplicate audit identified potential overlap requiring further manual review; these findings limit confidence in evaluation.

## 3. System approach
### Task 1: acronym expansion
The acronym module consults the curated glossary and applies context-aware handling for ambiguous cases. It distinguishes confirmed matches from cases where context is insufficient or multiple candidates exist. Expansions should be checked against the source document and page reference.

### Task 2: summarisation
The summarisation workflow uses Ollama with the `qwen2.5:1.5b` model. The archive includes scripts for inference and evaluation, five test passages, generated summaries and a reference summary. The recorded local run produced a 101-word summary from a 1,354-word passage under a 120-word limit, taking 7.00 seconds.

## 4. Evaluation
For the recorded Task 2 run, ROUGE scores against the supplied reference were: ROUGE-1 precision 0.5000, recall 0.4679, F1 0.4834; ROUGE-2 precision 0.2475, recall 0.2315, F1 0.2392; ROUGE-L precision 0.3627, recall 0.3394, F1 0.3507. These figures reflect a limited reference-based evaluation and are not evidence of general performance.

The safety evaluation previously recorded 10/20 pass (50%), indicating that refusal behaviour needs improvement. Kaggle benchmark evaluation remains pending. The review set is predominantly pending and should not be represented as fully human-validated.

## 5. Limitations and conclusion
The system is a prototype. OCR errors, ambiguous terminology, limited evaluation coverage, potential near-duplicate data and safety failures can affect reliability. The Ollama model configuration is not a fine-tuned model; no LoRA adapter or merged fine-tuned weights are included. Outputs require human verification against the original procurement documents. Future work should complete independent review, expand the test corpus, address safety failures and evaluate on additional documents.
