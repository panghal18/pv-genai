# BOSS CHALLENGE: Aggregate Signal & Seriousness Batch Analyzer
#
# Rules:
# - Design at least 3 clean, reusable functions yourself (you choose the names).
# - Helper functions MUST `return` values (only print at the bottom when reporting).
# - Do NOT crash on None, missing keys, blank strings, or bad age strings.
#
# Requirements for your batch analyzer on `batch_reports`:
# 1. `total_valid_reports`: count of valid (non-None / non-empty) report dicts.
# 2. `serious_count`: count of valid reports where `serious` equals "1"
#    (careful: handle both string "1" and integer 1!).
# 3. `elderly_serious_ids`: list of `safetyreportid`s where the case is BOTH
#    serious AND patient age >= 65.
#    (Careful: age "0" is a valid neonate, NOT missing; age "unknown" is invalid.)
# 4. `pt_case_counts`: dict mapping each Title Case reaction PT to how many
#    UNIQUE CASES reported it.
#    (PV Rule: if ONE case lists "Myalgia" twice, count it only ONCE for that case!)
# 5. `signal_candidates`: alphabetically sorted list of PTs reported in >= 2
#    unique cases.
#
# Expected Output (your formatting can vary slightly, numbers/lists must match):
# Valid reports: 5
# Serious count: 4
# Elderly serious IDs: ['2001', '2005']
# PT case counts:   {'Myalgia': 3, 'Nausea': 1, 'Rash': 1, 'Hepatotoxicity': 2}
# Signal candidates (>= 2 cases): ['Hepatotoxicity', 'Myalgia']

batch_reports = [
    {
        "safetyreportid": "2001",
        "serious": "1",
        "patient": {
            "patientonsetage": "72",
            "drug": [
                {"medicinalproduct": "ATORVASTATIN", "drugcharacterization": "1"},
                {"medicinalproduct": "ASPIRIN", "drugcharacterization": "2"},
            ],
            "reaction": [
                {"reactionmeddrapt": "  myalgia "},
                {"reactionmeddrapt": "MYALGIA"},
                {"reactionmeddrapt": "Nausea"},
            ],
        },
    },
    {
        "safetyreportid": "2002",
        "serious": 1,
        "patient": {
            "patientonsetage": "0",
            "reaction": [
                {"reactionmeddrapt": "Rash"},
                {"reactionmeddrapt": "Myalgia"},
            ],
        },
    },
    {
        "safetyreportid": "2003",
        "serious": "1",
        "patient": {
            "patientonsetage": "unknown",
            "reaction": [
                {"reactionmeddrapt": "Hepatotoxicity"},
                {"reactionmeddrapt": "myalgia"},
            ],
        },
    },
    None,
    {
        "safetyreportid": "2004",
        "serious": "2",
        "patient": {
            "patientonsetage": "68",
            "reaction": [
                {"reactionmeddrapt": "Hepatotoxicity"},
                {"reactionmeddrapt": "  "},
            ],
        },
    },
    {
        "safetyreportid": "2005",
        "serious": "1",
        "patient": {
            "patientonsetage": "65",
            "reaction": None,
        },
    },
]

# Write your functions and driver code below:
def serious_count (serious: str | int | None) -> int:
    """This functions returns 1 if the case is serious case i.e Serious equals 1"""
    try:
        if serious and int(serious) ==1:
            return 1
    except (TypeError,ValueError):
        pass
    return 0

def is_elderly(age: int | str | float | None, cutoff: int = 65) -> bool:
    try:
        if age is not None and int(age) >= cutoff:
             return True
    except (ValueError,TypeError):
        pass
    return False

def extract_unique_reactions(patient: dict) -> set[str]:
    unique_pt = set()
    for reaction in patient.get("reaction") or {}:
        if not reaction:
            continue
        pt = str(reaction.get("reactionmeddrapt") or "").strip()
        if pt:
            display_pt = pt.title()
            unique_pt.add (display_pt)
    return unique_pt

    
pt_counts = {}
total_valid_reports = 0
total_serious = 0
elderly_serious =[]
signal_candidates = []

for report in batch_reports  or []:
    is_serious = 0
    if not report:
        continue
    total_valid_reports += 1
    patient = report.get("patient") or {}
    is_serious = serious_count(report.get("serious"))
    total_serious += is_serious
    if is_serious == 1 and is_elderly(patient.get("patientonsetage")):
        elderly_serious.append(report.get("safetyreportid"))
    for pt in extract_unique_reactions(patient):
        pt_counts[pt] = pt_counts.get(pt,0) +1

for pt,count in pt_counts.items():
    if count >=2:
        signal_candidates.append(pt)
print ("Valid Reports:",total_valid_reports)
print ("Serious count:", total_serious)
print("Elderly serious IDs:",elderly_serious)
print("PT case counts:",pt_counts)
print("Signal candidates (>= 2 cases):",signal_candidates)

#################################Another Better Solution#######################################
def is_serious_case(serious: str | int | None) -> bool:
    """Return True if the FAERS serious flag equals 1."""
    if serious is None or isinstance(serious, bool):
        return False
    try:
        return int(serious) == 1
    except (TypeError, ValueError):
        return False


def parse_age(raw_age: str | int | float | None) -> int | None:
    """Safely parse raw patient age into an integer, or return None."""
    if raw_age is None or isinstance(raw_age, bool):
        return None
    try:
        return int(raw_age)
    except (TypeError, ValueError):
        return None


def extract_unique_reactions(patient: dict | None) -> list[str]:
    """Return unique, Title-Cased reaction PTs for one case (order preserved)."""
    cleaned = [
        str(r.get("reactionmeddrapt") or "").strip().title()
        for r in (patient or {}).get("reaction") or []
        if r and str(r.get("reactionmeddrapt") or "").strip()
    ]
    return list(dict.fromkeys(cleaned))


def analyze_safety_batch(
    reports: list[dict | None] | None,
    min_cases: int = 2,
) -> dict:
    """Summarize valid reports, serious cases, elderly serious IDs, and signal PTs."""
    valid_reports = 0
    serious_count = 0
    elderly_serious_ids = []
    pt_case_counts = {}

    for report in reports or []:
        if not report:
            continue

        valid_reports += 1
        patient = report.get("patient") or {}
        serious = is_serious_case(report.get("serious"))
        age = parse_age(patient.get("patientonsetage"))

        if serious:
            serious_count += 1
            if age is not None and age >= 65:
                report_id = report.get("safetyreportid") or "Unknown"
                elderly_serious_ids.append(report_id)

        for pt in extract_unique_reactions(patient):
            pt_case_counts[pt] = pt_case_counts.get(pt, 0) + 1

    signal_candidates = sorted(
        pt for pt, count in pt_case_counts.items() if count >= min_cases
    )

    return {
        "total_valid_reports": valid_reports,
        "serious_count": serious_count,
        "elderly_serious_ids": elderly_serious_ids,
        "pt_case_counts": pt_case_counts,
        "signal_candidates": signal_candidates,
    }


if __name__ == "__main__":
    summary = analyze_safety_batch(batch_reports)
    print(f"Valid reports: {summary['total_valid_reports']}")
    print(f"Serious count: {summary['serious_count']}")
    print(f"Elderly serious IDs: {summary['elderly_serious_ids']}")
    print(f"PT case counts: {summary['pt_case_counts']}")
    print(f"Signal candidates (>= 2 cases): {summary['signal_candidates']}")