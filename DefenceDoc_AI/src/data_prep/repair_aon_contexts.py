import pandas as pd
import shutil
from pathlib import Path

input_file = Path("data/processed/aon_context_repair_working.csv")
backup_file = Path("data/processed/aon_context_repair_working_backup.csv")

# Create backup before editing
shutil.copy2(input_file, backup_file)

# Read CSV
df = pd.read_csv(input_file, dtype=str, keep_default_na=False)

# Clean context for Record 43
record_43_context = (
    "The Annual Acquisition Plan (AAP) comprises four sections. "
    "Part A contains carry-over acquisition proposals from the previous "
    "year and proposals for which Acceptance of Necessity (AoN) has been "
    "accorded during the year. Part B includes acquisition proposals "
    "likely to be initiated for AoN in the forthcoming year. Part C lists "
    "cases under the Make and Design & Development categories, while "
    "Part D lists the amounts earmarked or quoted for procurement under OCPP."
)

mask = df["Record_Index"].str.strip() == "43"

if mask.sum() != 1:
    raise ValueError("Record 43 not found uniquely. No changes saved.")

df.loc[mask, "Repaired_Context"] = record_43_context

df.loc[mask, "Context_Review_Notes"] = (
    "Relevant administrative context from DAP 2020, paragraph 26. "
    "No additional information added."
)

df.loc[mask, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 166
record_166_context = (
    "For delegated power cases, copies of the draft Statement of Case (SoC) "
    "with an AoN cost up to ₹300 crore are forwarded to the designated "
    "departments and offices for examination. PIFA/IFA (Capital) carries "
    "out quantity vetting according to the procedure prescribed by "
    "the Ministry of Defence (Finance). HQ IDS examines interoperability "
    "and commonality of equipment across the three services. The concerned "
    "offices forward their comments within four weeks. The finalised SoC, "
    "taking these comments into account, is placed before the Services "
    "Procurement Board (SPB) for accord of AoN. After AoN is granted, "
    "the Service Headquarters undertakes internal vetting of the draft RFP."
)

mask_166 = df["Record_Index"].str.strip() == "166"

if mask_166.sum() != 1:
    raise ValueError("Record 166 not found uniquely.")

df.loc[mask_166, "Repaired_Context"] = record_166_context

df.loc[mask_166, "Context_Review_Notes"] = (
    "Administrative AoN processing context from DAP 2020, paragraph 23. "
    "Adjacent paragraph 24 on weapons/platform categorisation excluded."
)

df.loc[mask_166, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 185
record_185_context = (
    "AoN for categories under Buy schemes is valid for six months. "
    "For the Buy and Make (Indian) category and all Turnkey projects, "
    "AoN is valid for one year. The validity period commences from "
    "the date of formal issue of the minutes of the meeting of the "
    "AoN according authority."
)

mask_185 = df["Record_Index"].str.strip() == "185"

if mask_185.sum() != 1:
    raise ValueError("Record 185 not found uniquely.")

df.loc[mask_185, "Repaired_Context"] = record_185_context

df.loc[mask_185, "Context_Review_Notes"] = (
    "AoN validity policy from DAP 2020, paragraph 30. "
    "Context limited to the validity period and commencement date."
)

df.loc[mask_185, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 562
record_562_context = (
    "When a vendor changes its name during the procurement process, "
    "the case is processed by the Service Headquarters (SHQ). "
    "At the pre-contract stage, consent is given by the Director General "
    "(Acquisition) for schemes where AoN was granted by DPB or DAC. "
    "For schemes granted AoN by the Services Procurement Board (SPB) "
    "under delegated powers, consent is given by the respective "
    "designated service authority."
)

mask_562 = df["Record_Index"].str.strip() == "562"

if mask_562.sum() != 1:
    raise ValueError("Record 562 not found uniquely.")

df.loc[mask_562, "Repaired_Context"] = record_562_context

df.loc[mask_562, "Context_Review_Notes"] = (
    "Vendor name-change approval process, pre-contract stage, "
    "from DAP 2020 Appendix K. Post-contract details not included."
)

df.loc[mask_562, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 934
record_934_context = (
    "For Make-I category projects, AoN is valid for one year from "
    "the date of according AoN. For Make-II and Make-III categories, "
    "AoN is valid for six months. If the Expression of Interest (EoI) "
    "is not issued within the stipulated period, the Service "
    "Headquarters (SHQ) must seek revalidation with justification. "
    "SHQ constitutes a Project Facilitation Team (PFT) to act as "
    "the primary interface between SHQ and industry during the "
    "design and development stage."
)

mask_934 = df["Record_Index"].str.strip() == "934"

if mask_934.sum() != 1:
    raise ValueError("Record 934 not found uniquely.")

df.loc[mask_934, "Repaired_Context"] = record_934_context

df.loc[mask_934, "Context_Review_Notes"] = (
    "Make-category AoN validity and PFT administrative functions. "
    "DAP 2020, PDF page 346."
)

df.loc[mask_934, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 971
record_971_context = (
    "Typical timelines for undertaking Make-II projects are provided "
    "in Appendix L. Based on the complexity of the project, the AoN "
    "according authority may approve extended timelines when granting "
    "AoN. Any subsequent extension of timelines for a Make-II project "
    "may be approved by the designated senior service authority based "
    "on recommendations of the Project Facilitation Team (PFT)."
)

mask_971 = df["Record_Index"].str.strip() == "971"

if mask_971.sum() != 1:
    raise ValueError("Record 971 not found uniquely.")

df.loc[mask_971, "Repaired_Context"] = record_971_context

df.loc[mask_971, "Context_Review_Notes"] = (
    "Make-II project timeline and extension approval context. "
    "DAP 2020, paragraph 60."
)

df.loc[mask_971, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 1439
record_1439_context = (
    "To seek Acceptance of Necessity (AoN) for a lease case, "
    "a Statement of Case (SoC) is prepared using the prescribed "
    "format. A cost-benefit analysis is included in the SoC, "
    "along with the Letter of Request (LOR) and draft Request "
    "for Proposal (RFP). AoN is sought based on the total lease "
    "rental cost over the lease period, including insurance costs "
    "where applicable. For lease cases up to ₹500 crore, AoN is "
    "accorded by the Defence Procurement Board (DPB) after "
    "recommendation by the Services Procurement Board (SPB). "
    "For cases above ₹500 crore, AoN is accorded by the Defence "
    "Acquisition Council (DAC) after recommendation by the DPB."
)
print("Record 1439 context prepared:", record_1439_context)

# Apply updated Record 1439 context to dataframe
mask_1439 = df["Record_Index"].str.strip() == "1439"

if mask_1439.sum() != 1:
    raise ValueError("Record 1439 not found uniquely.")

df.loc[mask_1439, "Repaired_Context"] = record_1439_context

df.loc[mask_1439, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 1458
record_1458_context = (
    "If the original procurement decision remains unchanged, "
    "the subsequent Request for Proposal (RFP) must be issued "
    "within a period not exceeding the original AoN validity "
    "period from the date of retraction of the original RFP. "
    "The validity of AoN is six months from the date of issue "
    "of the minutes of the meeting of the AoN according authority. "
    "After AoN is granted, broad details of the project or "
    "procurement are to be published on the Ministry of Defence "
    "and Service Headquarters websites within one week, "
    "subject to security considerations."
)

mask_1458 = df["Record_Index"].str.strip() == "1458"

if mask_1458.sum() != 1:
    raise ValueError("Record 1458 not found uniquely.")

df.loc[mask_1458, "Repaired_Context"] = record_1458_context

df.loc[mask_1458, "Context_Review_Notes"] = (
    "AoN validity, RFP retraction and publication requirements. "
    "DAP 2020, PDF page 591."
)

df.loc[mask_1458, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 1748
record_1748_context = (
    "For scaled items, Acceptance of Necessity (AoN) by the "
    "Competent Financial Authority (CFA) involves vetting "
    "quantities and assessing the physical requirement of "
    "resources against fixed targets. For scaled items with "
    "computerised inventory systems, the Integrated Finance "
    "representative may vet quantities using the available "
    "system data. For non-scaled or non-inventory items, AoN "
    "depends on the justification provided for procurement. "
    "Such procurement should not introduce a new practice or "
    "change existing scales or policy unless the requirement "
    "is repetitive and requires an amendment to existing scales."
)

mask_1748 = df["Record_Index"].str.strip() == "1748"

if mask_1748.sum() != 1:
    raise ValueError("Record 1748 not found uniquely.")

df.loc[mask_1748, "Repaired_Context"] = record_1748_context

df.loc[mask_1748, "Context_Review_Notes"] = (
    "AoN by CFA: scaled, computerised-inventory and non-scaled "
    "items. DPM 2025, paragraph 4.4.4."
)

df.loc[mask_1748, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Clean context for Record 1792
record_1792_context = (
    "After Acceptance of Necessity (AoN) has been accorded, "
    "the Competent Financial Authority (CFA) may constitute "
    "a Procurement Committee (PC) at its discretion on a "
    "case-by-case basis. The committee may perform activities "
    "at different stages of procurement after AoN, including "
    "finalisation of the Request for Proposal (RFP) and "
    "Notice Inviting Tender (NIT)."
)

mask_1792 = df["Record_Index"].str.strip() == "1792"

if mask_1792.sum() != 1:
    raise ValueError("Record 1792 not found uniquely.")

df.loc[mask_1792, "Repaired_Context"] = record_1792_context

df.loc[mask_1792, "Context_Review_Notes"] = (
    "Procurement Committee activities after AoN. "
    "DPM 2025, paragraph 4.6.1."
)

df.loc[mask_1792, "Context_Repair_Status"] = "REPAIRED_PENDING_REVIEW"

# Save updated CSV
df.to_csv(input_file, index=False, encoding="utf-8-sig")

print("Record 43 repaired successfully.")
print("Backup created:", backup_file)
print("Updated file:", input_file)
print("Other records remain unchanged.")