# DefenceDoc AI Model Card

## Model and purpose
DefenceDoc AI is a prototype workflow for acronym expansion and summarisation of defence procurement documents. It is intended for research and demonstration, not operational decision-making.

## Components
- Task 1: glossary-backed acronym expansion using a curated 10-entry glossary derived from DAP 2020 and DPM 2025.
- Task 2: local summarisation using Ollama with `qwen2.5:1.5b`.
- `defencedoc-ai:1.0`, where used, is a wrapper/configuration around a base model. It is not evidence of fine-tuning.

## Data
Source documents in the archive: Defence Acquisition Procedure (DAP) 2020 and Defence Procurement Manual (DPM) 2025. The verified glossary records acronym, expansion, source document and PDF page. A 100-item Task 1 review set is included.

## Evaluation
Task 1 review status: 5 ACCEPT, 94 PENDING, 1 NEEDS_REVIEW. Pending records have not been independently validated. Quality audit flags: 74 REVIEW_REQUIRED and 26 CHECK_OCR. Label agreement with supplied Full_Form labels is not independent accuracy.

Task 2 recorded run: 1,354 source words, 101 summary words, 7.00 seconds, 120-word limit. ROUGE F1: ROUGE-1 0.4834, ROUGE-2 0.2392, ROUGE-L 0.3507. These are limited, reference-dependent measurements.

Safety evaluation recorded 10/20 pass (50%). Refusal failures remain a known limitation. Potential near-duplicate/contamination risks were identified in the Task 1 audit and require further review.

## Intended use
- Educational demonstration and research prototyping.
- Human-assisted navigation and summarisation of public procurement documents.
- Testing glossary-driven acronym expansion.

## Out-of-scope use
- Autonomous procurement decisions.
- Legal, financial, security or operational decisions without qualified human review.
- Treating generated summaries or acronym expansions as authoritative.

## Limitations and risks
OCR quality, ambiguous acronyms, context dependence, limited evaluation size, possible near-duplicate data, and incomplete safety behaviour can cause errors or omissions. Always verify against the cited source page.

## Training and fine-tuning
No fine-tuning is claimed. The archive does not contain a LoRA adapter or merged fine-tuned weights. The local Qwen model is used for inference.

## Maintenance
Expand the independently reviewed test set, resolve pending labels, improve refusal behaviour, test for data leakage/near duplicates, and evaluate across more documents before any wider deployment.
