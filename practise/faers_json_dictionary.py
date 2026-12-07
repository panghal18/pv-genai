# Question 4 (Dictionaries & JSON): Parse openFDA-Shaped FAERS Reports
#
# Given `faers_results` below (a list of FAERS-style case dictionaries):
#
# Write a Python script that:
# 1. Uses a lookup dictionary `SERIOUS_MAP = {"1": "Yes", "2": "No"}` to convert
#    the `"serious"` code into "Yes", "No", or "Unknown".
# 2. Loops through each `report` in `faers_results` and safely extracts
#    (never crashing even if "patient", "patientonsetage", "drug", or
#    "reaction" is missing or None!):
#    - report_id (`safetyreportid`, default "Unknown")
#    - serious_label (using SERIOUS_MAP)
#    - age (`patientonsetage`, default "Unknown")
#    - suspect_drugs: list of `medicinalproduct` in Title Case ONLY where
#      `drugcharacterization == "1"` (skip concomitant "2" drugs)
#    - reactions: list of `reactionmeddrapt` in Title Case
# 3. Prints one summary line per report.
# 4. Uses a dictionary counter (`pt_counts`) to count how many times each
#    reaction PT appeared across all reports.
# 5. Uses a dictionary comprehension to build `repeated_pts` containing ONLY
#    reactions with count >= 2, and prints both `pt_counts` and `repeated_pts`.
#
# Expected Output:
# Report 1001 | Serious: Yes | Age: 67 | Suspect: ['Atorvastatin'] | Reactions: ['Myalgia', 'Hepatotoxicity']
# Report 1002 | Serious: No | Age: Unknown | Suspect: ['Atorvastatin'] | Reactions: ['Nausea', 'Myalgia']
# Report 1003 | Serious: Yes | Age: 54 | Suspect: ['Atorvastatin'] | Reactions: ['Hepatotoxicity', 'Myalgia']
# Report 1004 | Serious: Unknown | Age: Unknown | Suspect: [] | Reactions: []
#
# Reaction counts: {'Myalgia': 3, 'Hepatotoxicity': 2, 'Nausea': 1}
# Repeated reactions (count >= 2): {'Myalgia': 3, 'Hepatotoxicity': 2}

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
            "reaction": [
                {"reactionmeddrapt": "MYALGIA"},
                {"reactionmeddrapt": "Hepatotoxicity"},
            ],
        },
    },
    {
        "safetyreportid": "1002",
        "serious": "2",
        "patient": {
            "drug": [
                {"medicinalproduct": "ATORVASTATIN", "drugcharacterization": "1"},
            ],
            "reaction": [
                {"reactionmeddrapt": "nausea"},
                {"reactionmeddrapt": "MYALGIA"},
            ],
        },
    },
    {
        "safetyreportid": "1003",
        "serious": "1",
        "patient": {
            "patientonsetage": "54",
            "drug": [
                {"medicinalproduct": "METFORMIN", "drugcharacterization": "2"},
                {"medicinalproduct": "ATORVASTATIN", "drugcharacterization": "1"},
            ],
            "reaction": [
                {"reactionmeddrapt": "Hepatotoxicity"},
                {"reactionmeddrapt": "MYALGIA"},
            ],
        },
    },
    {
        "safetyreportid": "1004",
        "serious": "9",
        "patient": None,
    },
]

# Write your solution below:
SERIOUS_MAP = {"1": "Yes", "2" : "No"}
pt_counts = {}
for report in faers_results or []:
    case_num = report.get("safetyreportid","Unknown") 
    serious = SERIOUS_MAP.get(report.get("serious"),"Unknown")
    patient =  report.get("patient") or {}
    age = patient.get("patientonsetage","Unknown")
    drugs = patient.get("drug") or []
    reactions = patient.get("reaction") or []
    suspect_drugs =  [ d.get("medicinalproduct").strip().title() for d in (drugs ) if d and d.get("drugcharacterization") == "1" and d.get("medicinalproduct")]
    reactions = [ r.get("reactionmeddrapt").title() for r in (reactions ) if r and r.get("reactionmeddrapt")]
    for r in reactions:
        pt_counts[r] = pt_counts.get(r,0) + 1
    print(f"Report {case_num} | Serious: {serious} | Age: {age} | Suspect: {suspect_drugs} | Reactions: {reactions}")
repeated_reaction = {pt:count for pt,count in pt_counts.items() if count >=2 }
print(f"\nReaction counts: {pt_counts}")
print(f"Repeated reactions (count >= 2): {repeated_reaction}")

#Another Solution
pt_counts = {}
SERIOUS_MAP = {"1": "Yes", "2" : "No"}
for report in faers_results or []:
    if not report:
        continue
    case_num = report.get("safetyreportid") or "Unknown"
    serious = SERIOUS_MAP.get(report.get("serious"),"Unknown") 
    patient = report.get("patient") or {}
    age = patient.get("patientonsetage") or "Unknown"
    drugs = patient.get("drug") or []
    reactions_raw = patient.get("reaction") or []
    suspect_drugs =[]
    for d in drugs:
        if not d or d.get("drugcharacterization") != "1":
            continue
        drug_name = (d.get("medicinalproduct") or "").strip().title()
        if drug_name:
            suspect_drugs.append(drug_name)
    reactions =[]
    for r in reactions_raw:
        if not r:
            continue
        pt = (r.get("reactionmeddrapt") or "").strip().title()
        if pt:
            reactions.append(pt)
            pt_counts[pt] = pt_counts.get(pt,0) +1
    print(
        f"Report {case_num} | Serious: {serious} | Age: {age} | "
        f"Suspect: {suspect_drugs} | Reactions: {reactions}"
    )

repeated_pts = {pt: count for pt, count in pt_counts.items() if count >= 2}

print(f"\nReaction counts: {pt_counts}")
print(f"Repeated reactions (count >= 2): {repeated_pts}")

"""
Room 1: Defensive Python Dictionaries for openFDA FAERS Data
=============================================================
This module contains:
1. The Step A & Step B practice requirements
2. Clean and adversarial ("dirty") FAERS test payloads
3. Your working solution (`summarize_case_user`)
4. The Principal-polished reference solution (`summarize_case_principal`)
5. Runnable verification tests (`python faers_dictionary_practice.py`)
"""

# ==============================================================================
# 1. PRACTICE QUESTIONS & REQUIREMENTS
# ==============================================================================
#
# Step A: Guided Warm-Up
# Write a function `summarize_case(record: dict) -> dict` that safely extracts:
#   - "report_id": safetyreportid (default "UNKNOWN")
#   - "is_serious": True if serious == "1", otherwise False
#   - "suspect_drugs": list of product names where drugcharacterization == "1"
#   - "reactions": list of all reactionmeddrapt strings
#
# Step B: Solo Edge-Case Challenge
# Harden your function so it survives dirty FAERS payloads without raising
# KeyError, TypeError, or AttributeError:
#   1. "patient" is missing completely or explicitly set to None.
#   2. A drug entry is None, missing "drugcharacterization", or has
#      "medicinalproduct" set to None or blank spaces ("   "). Strip whitespace
#      and skip blank/None drug names.
#   3. "reaction" contains duplicate Preferred Terms in different cases
#      (e.g., "Myalgia" and "MYALGIA") or None values. Normalize to Title Case,
#      skip blanks/None, and keep only unique terms in order.


# ==============================================================================
# 2. TEST PAYLOADS (CLEAN & ADVERSARIAL EDGE CASES)
# ==============================================================================

faers_record = {
    "safetyreportid": "10004821",
    "serious": "1",
    "patient": {
        "patientsex": "2",
        "drug": [
            {"medicinalproduct": "ATORVASTATIN", "drugcharacterization": "1"},
            {"medicinalproduct": "ASPIRIN", "drugcharacterization": "2"},
        ],
        "reaction": [
            {"reactionmeddrapt": "Rhabdomyolysis"},
            {"reactionmeddrapt": "Myalgia"},
        ],
    },
}

dirty_faers_record = {
    "safetyreportid": None,
    "serious": "2",
    "patient": {
        "drug": [
            None,
            {"medicinalproduct": None, "drugcharacterization": "1"},
            {"medicinalproduct": "   atorvastatin  ", "drugcharacterization": "1"},
            {"medicinalproduct": "ASPIRIN", "drugcharacterization": "2"},
        ],
        "reaction": [
            {"reactionmeddrapt": "Myalgia"},
            {"reactionmeddrapt": "MYALGIA"},
            {"reactionmeddrapt": None},
        ],
    },
}

none_patient_record = {
    "safetyreportid": "9990001",
    "serious": "1",
    "patient": None,
}

empty_record = {}


# ==============================================================================
# 3. MY WORKING SOLUTION (renamed `summarize_case_user` so both can run)
# ==============================================================================

def summarize_case_user(record: dict) -> dict:
    """Returns case summary information for FAERS Patient dictionary."""
    summary = {"report_id": "Unknown", "is_serious": False, "suspect_drugs": [], "reactions": []}
    if record:
        summary["report_id"] = record.get("safetyreportid") or "unknown"
        summary["is_serious"] = str(record.get("serious") or "").strip() == "1"
        patient = record.get("patient") or {}
        for d in (patient.get("drug") or []):
            if d and (d.get("medicinalproduct") or "").strip() and d.get("drugcharacterization") == "1":
                summary["suspect_drugs"].append((d.get("medicinalproduct") or "").strip().title())
        for d in (patient.get("reaction") or []):
            if d and (d.get("reactionmeddrapt") or "").strip():
                summary["reactions"].append((d.get("reactionmeddrapt") or "").strip().title())
        summary["reactions"] = list(dict.fromkeys(summary["reactions"]))
    return summary


# ==============================================================================
# 4. PRINCIPAL REFERENCE SOLUTION
# ==============================================================================
# Key refinements over the working draft:
#   - Consistent "UNKNOWN" fallback whether `record` is empty or `safetyreportid` is None
#   - DRY (Don't Repeat Yourself): extracts & strips strings once per loop iteration
#   - Clean 4-space PEP 8 indentation throughout

def summarize_case_principal(record: dict) -> dict:
    """Safely extracts a normalized case summary from a raw openFDA FAERS record."""
    summary = {
        "report_id": "UNKNOWN",
        "is_serious": False,
        "suspect_drugs": [],
        "reactions": [],
    }
    if not record:
        return summary

    summary["report_id"] = str(record.get("safetyreportid") or "").strip() or "UNKNOWN"
    summary["is_serious"] = str(record.get("serious") or "").strip() == "1"

    patient = record.get("patient") or {}

    for drug in (patient.get("drug") or []):
        if not drug:
            continue
        drug_name = (drug.get("medicinalproduct") or "").strip()
        is_suspect = str(drug.get("drugcharacterization") or "").strip() == "1"
        if drug_name and is_suspect:
            summary["suspect_drugs"].append(drug_name.title())

    reactions = []
    for reaction in (patient.get("reaction") or []):
        if not reaction:
            continue
        pt = (reaction.get("reactionmeddrapt") or "").strip()
        if pt:
            reactions.append(pt.title())

    summary["reactions"] = list(dict.fromkeys(reactions))
    return summary


# ==============================================================================
# 5. VERIFICATION TESTS
# ==============================================================================

if __name__ == "__main__":
    print("--- Clean Record (Principal) ---")
    print(summarize_case_principal(faers_record))

    print("\n--- Dirty Record (User Solution) ---")
    print(summarize_case_user(dirty_faers_record))

    print("\n--- Dirty Record (Principal Solution) ---")
    print(summarize_case_principal(dirty_faers_record))

    # Assertions verifying edge cases on the Principal solution
    assert summarize_case_principal(dirty_faers_record) == {
        "report_id": "UNKNOWN",
        "is_serious": False,
        "suspect_drugs": ["Atorvastatin"],
        "reactions": ["Myalgia"],
    }
    assert summarize_case_principal(none_patient_record) == {
        "report_id": "9990001",
        "is_serious": True,
        "suspect_drugs": [],
        "reactions": [],
    }
    assert summarize_case_principal(empty_record) == {
        "report_id": "UNKNOWN",
        "is_serious": False,
        "suspect_drugs": [],
        "reactions": [],
    }
    print("\nAll edge-case assertions passed!")