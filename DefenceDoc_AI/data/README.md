# Data Sources & Provenance

All source documents in `data/raw/` are openly published Indian government procurement manuals:

| Document | Publisher | Public Source | File | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Defence Acquisition Procedure (DAP) 2020 | Ministry of Defence, Government of India | `https://www.mod.gov.in/` | `data/raw/DAP_2020.pdf` | Unclassified public procurement policy |
| Defence Procurement Manual (DPM) 2025 | Ministry of Defence, Government of India | `https://www.mod.gov.in/` | `data/raw/DPM_2025.pdf` | Unclassified public procurement manual |

## Folder Layout
- `data/raw/`: Original downloaded PDFs.
- `data/processed/`: Cleaned text (`cleaned/`), 10-entry source-verified glossary (`verified_glossary.csv`), curated acronym records, and 5 Task 2 test passages/summaries.
- `data/test/`: 100-item Task 1 evaluation review set (`task1_test_set_100_review.csv` and `.xlsx`).
