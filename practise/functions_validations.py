# Question 1 (Functions & Error Handling): Build Reusable PV Assessment Functions
#
# Instead of one big script, split your FAERS logic into 3 clean, testable functions.
# Remember: helper functions should `return` values (NOT `print` inside them!).
#
# Write these 3 functions:
#
# 1. `parse_age(raw_age: str | int | float | None) -> int | None`
#    - If `raw_age` is None, return None.
#    - Use `try / except (ValueError, TypeError):` to convert `raw_age` with `int(...)`.
#      (If `raw_age` is messy like "67 yrs" or "", return None instead of crashing.)
#
# 2. `is_elderly(age: int | None, cutoff: int = 65) -> bool`
#    - Returns True ONLY if `age` is not None AND `age >= cutoff`, else False.
#      (Careful: `None >= 65` crashes with TypeError if you don't check for None first!)
#
# 3. `assess_case(report: dict) -> dict`
#    - Safely reads the report (even if `"patient"` is None or missing) and calls
#      your `parse_age(...)` and `is_elderly(...)` functions!
#    - Returns a clean summary dictionary with these exact keys:
#      {
#          "report_id": ...,      # safetyreportid (default "Unknown")
#          "age": ...,            # int or None (from parse_age)
#          "elderly": ...,        # bool (from is_elderly)
#          "serious": ...,        # True if serious == "1", else False
#          "suspect_drugs": ...,  # list of Title Case names where drugcharacterization == "1"
#      }
#
# Finally, loop through `faers_results` below, call `assess_case(report)` on each,
# and print the returned dictionary.
#
# Expected Output:
# {'report_id': '1001', 'age': 67, 'elderly': True, 'serious': True, 'suspect_drugs': ['Atorvastatin']}
# {'report_id': '1002', 'age': None, 'elderly': False, 'serious': False, 'suspect_drugs': ['Metformin']}
# {'report_id': '1003', 'age': None, 'elderly': False, 'serious': True, 'suspect_drugs': []}

faers_results = [
    {
        "safetyreportid": "1001",
        "serious": "1",
        "patient": {
            "patientonsetage": "67",
            "drug": [
                {"medicinalproduct": "ATORVASTATIN", "drugcharacterization": "1"},
                {"medicinalproduct": "ASPIRIN", "drugcharacterization": "2"},
            ],
        },
    },
    {
        "safetyreportid": "1002",
        "serious": "2",
        "patient": {
            "patientonsetage": "67 yrs",
            "drug": [
                {"medicinalproduct": "METFORMIN", "drugcharacterization": "1"},
            ],
        },
    },
    {
        "safetyreportid": "1003",
        "serious": "1",
        "patient": None,
    },
]

# Write your 3 functions and driver loop below:

def parse_age(raw_age: str | int | float | None ) -> int | None:
    """safely converts raw age to integer or None"""
    if raw_age is None:
        return None
    try:
        return int(raw_age)
    except (TypeError,ValueError):
        return None 

def is_elderly(age: int | None, cutoff: int = 65) -> bool:
    if age is not None and age >= cutoff:
        return True
    else:
        return False

def assess_case (record: dict) -> dict:
    """Safely extracts a normalized case summary from a raw openFDA FAERS record."""
    summary = {
        "report_id": "UNKNOWN",
        "age" : None,
        "elderly": False,
        "serious": False,
        "suspect_drugs": []
    }
    if not record:
        return summary
    summary["report_id"] = record.get("safetyreportid") or "Unknown"
    patient = record.get("patient") or {}
    summary["age"] = parse_age(patient.get("patientonsetage"))
    summary["elderly"] = is_elderly(summary["age"])
    summary["serious"] =  str(record.get("serious") or "").strip() == "1"

    for drug in (patient.get("drug") or []):
        if not drug:
            continue
        drug_name = (drug.get("medicinalproduct") or "").strip()
        is_suspect = str(drug.get("drugcharacterization") or "").strip() == "1"
        if drug_name and is_suspect:
            summary["suspect_drugs"].append(drug_name.title())
    return summary

for report in faers_results or []:
    print(assess_case(report))
