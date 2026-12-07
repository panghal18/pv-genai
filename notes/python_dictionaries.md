# Python Dictionaries (`dict`) — Study & Quick-Reference Notes

Think of a Python `dict` like an **Argus / CIOMS case form**: instead of looking up data by position number (`0, 1, 2`), you look it up by **field name (key)**.

Every JSON response from **openFDA FAERS**, **DailyMed**, and **LLM APIs** comes into Python as a `dict` (or a `list` of `dict`s).

---

## 1. Creating a Dictionary & Key Rules

```python
case = {
    "safetyreportid": "10045291",
    "serious": "1",
    "patient_age": 67,
    "reactions": ["Myalgia", "Hepatotoxicity"],
}
```

**4 Core Rules:**
1. **Keys must be unique:** Assigning to an existing key overwrites the old value.
2. **Keys are case-sensitive:** `"Drug"` and `"drug"` are different keys.
3. **Keys must be immutable:** Almost always `str` (sometimes `int` or `tuple`)—never a `list`. Values can be anything (`str`, `int`, `None`, `list`, or nested `dict`).
4. **Order is preserved:** Since Python 3.7+, dictionaries remember insertion order.

---

## 2. Reading Values Safely (`[]` vs `.get()`)

```python
# 1. Square brackets [] -> CRASHES with KeyError if the key is missing
report_id = case["safetyreportid"]

# 2. .get(key, default) -> SAFE! Returns default (or None) if missing
outcome = case.get("outcome", "Unknown")   # "Unknown"
country = case.get("country")              # None
```

### The `None` Trap in Nested Dictionaries (CRITICAL!)
If a key **exists** in JSON with value `None` (e.g., `{"patient": None}`):
* `report.get("patient", {})` returns **`None`** (NOT `{}`!), because `"patient"` was present.
* Calling `.get(...)` on `None` crashes with `AttributeError`.

**Safe pattern for nested dicts & lists:**
```python
patient = report.get("patient") or {}
age = patient.get("patientonsetage") or "Unknown"
drugs = patient.get("drug") or []
```

### Operator Precedence Trap with `or ""`
Always wrap `or ""` in **parentheses** before calling string methods:
```python
# WRONG: .strip().title() only runs on "", NOT on d.get(...)!
name = d.get("medicinalproduct") or "".strip().title()

# RIGHT: safely falls back to "" first, THEN strips and title-cases
name = (d.get("medicinalproduct") or "").strip().title()
```

---

## 3. Adding, Updating, and Deleting Keys

```python
case = {"id": "1001", "serious": "1"}

# Add a new key OR overwrite an existing one
case["country"] = "IN"
case["serious"] = "2"

# Update multiple keys at once
case.update({"country": "US", "outcome": "Recovered"})

# Delete safely (does not crash if missing when default None is given)
removed = case.pop("outcome", None)

# Delete strictly (crashes with KeyError if missing)
# del case["outcome"]
```

---

## 4. Checking Keys & Looping

Checking membership with `in` is **$O(1)$ instant** (just like a `set`), and **`in` checks keys—not values**.

```python
counts = {"Myalgia": 12, "Nausea": 8, "Rash": 3}

if "Myalgia" in counts:
    print("Found!")

# Keys only (default)
for pt in counts:
    print(pt)

# Values only
for c in counts.values():
    print(c)

# Both key and value (most common)
for pt, c in counts.items():
    print(f"{pt}: {c}")
```

---

## 5. The 3 Essential Dictionary Patterns

### Pattern A: Frequency Counter (Used in Floor 1)
```python
pts = ["Nausea", "Myalgia", "Nausea", "Rash", "Nausea"]
pt_counts = {}

for pt in pts:
    pt_counts[pt] = pt_counts.get(pt, 0) + 1
# {'Nausea': 3, 'Myalgia': 1, 'Rash': 1}
```

### Pattern B: Grouping Items Under a Key (Dict of Lists)
```python
pairs = [("Atorvastatin", "Myalgia"), ("Metformin", "Nausea"), ("Atorvastatin", "Rash")]
by_drug = {}

for drug, rx in pairs:
    by_drug.setdefault(drug, []).append(rx)
# {'Atorvastatin': ['Myalgia', 'Rash'], 'Metformin': ['Nausea']}
```

### Pattern C: Lookup / Mapping Table (Replaces `if / elif` Chains)
```python
SERIOUS_MAP = {"1": "Yes", "2": "No"}
serious_label = SERIOUS_MAP.get(report.get("serious"), "Unknown")
```

---

## 6. Dictionary Comprehensions

Filter or transform dictionaries in one line:
```python
pt_counts = {"Myalgia": 3, "Hepatotoxicity": 2, "Nausea": 1}

repeated_pts = {pt: count for pt, count in pt_counts.items() if count >= 2}
# {'Myalgia': 3, 'Hepatotoxicity': 2}
```

---

## 7. Copying & Merging Traps

### Aliasing Bug (`=` does NOT copy!)
```python
a = {"drug": "Aspirin"}
b = a                     # Points to the SAME dictionary in memory!
b["drug"] = "Ibuprofen"   # Also modifies `a`!

# Shallow copy (safe for flat dicts):
b = a.copy()

# Deep copy (required when dicts contain nested lists or dicts):
import copy
b = copy.deepcopy(a)
```

### Merging Two Dictionaries (Python 3.9+)
```python
defaults = {"serious": "Unknown", "country": "Unknown"}
overrides = {"serious": "1"}
merged = defaults | overrides   # Right side wins: {'serious': '1', 'country': 'Unknown'}
```

---

## 8. JSON ↔ Python Mapping

| JSON | Python |
| :--- | :--- |
| Object `{ "a": 1 }` | `dict` |
| Array `[1, 2]` | `list` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

---

## 9. Complete PV Reference Example (Safe Nested FAERS Parsing)

```python
SERIOUS_MAP = {"1": "Yes", "2": "No"}
pt_counts = {}

for report in faers_results or []:
    if not report:
        continue

    case_num = report.get("safetyreportid") or "Unknown"
    serious = SERIOUS_MAP.get(report.get("serious"), "Unknown")
    patient = report.get("patient") or {}
    age = patient.get("patientonsetage") or "Unknown"

    suspect_drugs = []
    for d in patient.get("drug") or []:
        if not d or d.get("drugcharacterization") != "1":
            continue
        drug_name = (d.get("medicinalproduct") or "").strip().title()
        if drug_name:
            suspect_drugs.append(drug_name)

    reactions = []
    for r in patient.get("reaction") or []:
        if not r:
            continue
        pt = (r.get("reactionmeddrapt") or "").strip().title()
        if pt:
            reactions.append(pt)
            pt_counts[pt] = pt_counts.get(pt, 0) + 1

    print(
        f"Report {case_num} | Serious: {serious} | Age: {age} | "
        f"Suspect: {suspect_drugs} | Reactions: {reactions}"
    )

repeated_pts = {pt: count for pt, count in pt_counts.items() if count >= 2}
print(f"\nReaction counts: {pt_counts}")
print(f"Repeated reactions (count >= 2): {repeated_pts}")
```
---

## 10. `dict.fromkeys()` (Deduplication & Quick Setup)

`dict.fromkeys(iterable, value=None)` creates a dictionary from keys with a shared starting value.

```python
# 1. Order-preserving deduplication (fast O(N) trick from Q1)
items = ["Nausea", "Headache", "Nausea", "Rash"]
unique_items = list(dict.fromkeys(items))
# ['Nausea', 'Headache', 'Rash']

# 2. Initialize keys with a safe immutable default (0, None, False, str)
counts = dict.fromkeys(["Nausea", "Myalgia", "Rash"], 0)
# {'Nausea': 0, 'Myalgia': 0, 'Rash': 0}

icrs_check = dict.fromkeys(["patient", "reporter", "drug", "reaction"], "Missing")
```

### ⚠️ Senior Trap: NEVER Pass `[]` or `{}` to `dict.fromkeys()`
```python
# BUG: All keys share the EXACT SAME list in memory!
by_drug = dict.fromkeys(["Atorvastatin", "Metformin"], [])
by_drug["Atorvastatin"].append("Myalgia")
# {'Atorvastatin': ['Myalgia'], 'Metformin': ['Myalgia']}  <-- Metformin got polluted!

# FIX: Use a dictionary comprehension when each key needs its own list or dict
by_drug = {drug: [] for drug in ["Atorvastatin", "Metformin"]}
by_drug["Atorvastatin"].append("Myalgia")
# {'Atorvastatin': ['Myalgia'], 'Metformin': []}
```