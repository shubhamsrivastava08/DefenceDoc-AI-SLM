
import re
import pandas as pd
from pathlib import Path


class AcronymExpander:

    def __init__(self, dataset_path):
        self.dataset_path = Path(dataset_path)
        self.acronym_map = {}
        self.load_dataset()

    def load_dataset(self):
        if not self.dataset_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.dataset_path}"
            )

        df = pd.read_csv(self.dataset_path)

        for _, row in df.iterrows():
            acronym = str(row["Acronym"]).strip().upper()
            full_form = str(row["Full_Form"]).strip()

            if acronym and full_form:
                self.acronym_map.setdefault(acronym, set()).add(full_form)

        # DPM 2025 lists these alternative meanings for DAP.
        self.acronym_map.setdefault("DAP", set()).add("Delivery at Point")

        print(f"Loaded {len(self.acronym_map)} unique acronyms.")

    def find_context(self, text, start, end, window=150):
        left = max(0, start - window)
        right = min(len(text), end + window)
        return text[left:right].strip()

    def resolve_dap(self, context):
        text = context.lower()

        acquisition_cues = [
            "procurement", "acquisition", "defence acquisition",
            "dap 2020", "armed forces", "ministry of defence",
            "vendor", "tender", "capital acquisition"
        ]

        delivery_cues = [
            "delivery point", "point of delivery",
            "delivery location", "consignee",
            "destination", "shipping"
        ]

        acquisition_score = sum(
            cue in text for cue in acquisition_cues
        )
        delivery_score = sum(
            cue in text for cue in delivery_cues
        )

        if acquisition_score > delivery_score and acquisition_score > 0:
            return "Defence Acquisition Procedure"

        if delivery_score > acquisition_score and delivery_score > 0:
            return "Delivery at Point"

        return None

    def expand(self, text):
        text = str(text)

        pattern = r"\b[A-Z]{2,10}\b|\b[A-Z][a-z][A-Za-z0-9]{0,8}\b"
        words = list(re.finditer(pattern, text))

        results = []
        unknown = []
        detected = set()

        for match in words:
            word = match.group()
            acronym = word.upper()

            if acronym in detected:
                continue

            detected.add(acronym)

            if acronym not in self.acronym_map:
                if word.isupper() and len(word) >= 2:
                    unknown.append(word)
                continue

            context = self.find_context(
                text, match.start(), match.end()
            )

            if acronym == "DAP":
                expansion = self.resolve_dap(context)

                if expansion:
                    results.append({
                        "status": "found",
                        "acronym": word,
                        "expansion": expansion,
                        "context": context,
                        "meaning": f"{word} stands for {expansion}."
                    })
                else:
                    results.append({
                        "status": "ambiguous",
                        "acronym": word,
                        "expansion": sorted(self.acronym_map[acronym]),
                        "context": context,
                        "meaning": "Context is insufficient to select one meaning."
                    })

                continue

            expansions = sorted(self.acronym_map[acronym])

            if len(expansions) > 1:
                results.append({
                    "status": "ambiguous",
                    "acronym": word,
                    "expansion": expansions,
                    "context": context,
                    "meaning": "Multiple meanings require more context."
                })
            else:
                results.append({
                    "status": "found",
                    "acronym": word,
                    "expansion": expansions[0],
                    "context": context,
                    "meaning": f"{word} stands for {expansions[0]}."
                })

        return {
            "status": "success" if results else "not_found",
            "total_detected": len(results),
            "results": results,
            "unknown_acronyms": list(dict.fromkeys(unknown))
        }


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]

    dataset = (
        project_root
        / "data"
        / "processed"
        / "verified_glossary.csv"
    )

    expander = AcronymExpander(dataset)

    while True:
        sentence = input(
            "\nEnter a defence-related sentence (or exit): "
        )

        if sentence.strip().lower() == "exit":
            print("Exiting Acronym Expander.")
            break

        result = expander.expand(sentence)

        print("\nResult:")
        for key, value in result.items():
            print(f"{key}: {value}")
