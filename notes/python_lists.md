# Python Lists — Revision Cheat Sheet

A **list** is an ordered, mutable (changeable) collection that allows duplicates.

---

## 1. Indexing & Slicing

Lists are **0-indexed** and support **negative indexing** from the end.

```python
events = ["Nausea", "Headache", "Dizziness", "Rash", "Fever"]

events[0]      # "Nausea" (first)
events[-1]     # "Fever" (last)
events[-2]     # "Rash" (second to last)
```

### Slicing: `list[start : stop : step]`
Returns a **new** sublist. `start` is inclusive, `stop` is **exclusive**.

```python
events[1:4]    # ["Headache", "Dizziness", "Rash"] (indexes 1, 2, 3)
events[:3]     # ["Nausea", "Headache", "Dizziness"] (first 3)
events[2:]     # ["Dizziness", "Rash", "Fever"] (index 2 to end)
events[::-1]   # ["Fever", "Rash", "Dizziness", "Headache", "Nausea"] (reversed copy)
```

---

## 2. Essential List Methods

Always know whether a method **mutates in-place** (returns `None`) or **returns a new value**.

| Method / Function | What It Does | Mutates In-Place? | Example (`a = ["A", "B"]`) |
| :--- | :--- | :--- | :--- |
| `.append(x)` | Adds **one item** to the end | Yes (`None`) | `a.append("C")` -> `["A", "B", "C"]` |
| `.extend(iter)` | Adds **all items** from another list | Yes (`None`) | `a.extend(["C", "D"])` -> `["A", "B", "C", "D"]` |
| `.insert(i, x)` | Inserts `x` at index `i` | Yes (`None`) | `a.insert(0, "Z")` -> `["Z", "A", "B"]` |
| `.pop(i)` | Removes & **returns** item at `i` (default: last) | Yes (returns item) | `last = a.pop()` -> `"B"` |
| `.remove(x)` | Removes first matching `x` (crashes if missing) | Yes (`None`) | `a.remove("A")` -> `["B"]` |
| `.sort()` | Sorts list permanently | Yes (`None`) | `a.sort(reverse=True)` |
| `sorted(a)` | Returns a **new** sorted list (original safe) | **No** | `new_a = sorted(a)` |
| `.copy()` | Returns a **shallow** copy | **No** | `b = a.copy()` |
| `.count(x)` | Counts occurrences of `x` | **No** | `a.count("A")` -> `1` |
| `.index(x)` | Index of first `x` (crashes if missing) | **No** | `a.index("B")` -> `1` |

### Common Traps
```python
# 1. append vs extend
drugs_a = ["Aspirin"]
drugs_a.append(["Ibuprofen", "Naproxen"])  # ["Aspirin", ["Ibuprofen", "Naproxen"]] (Nested!)

drugs_b = ["Aspirin"]
drugs_b.extend(["Ibuprofen", "Naproxen"])  # ["Aspirin", "Ibuprofen", "Naproxen"]   (Flat!)

# 2. Never assign an in-place method
events = ["Nausea", "Headache", "Dizziness"]
bad = events.sort()      # bad is None! (and 'events' is now mutated)
good = sorted(events)    # returns a new sorted list; original stays untouched
```

---

## 3. Custom Sorting with `key=`

Pass the **function itself** (no parentheses) to `key=`.

```python
events = ["dizziness", "Hepatotoxicity", "nausea", "Acute Kidney Injury"]

# Case-insensitive alphabetical sort
sorted(events, key=str.lower)
# -> ["Acute Kidney Injury", "dizziness", "Hepatotoxicity", "nausea"]

# Sort by string length
sorted(events, key=len)
# -> ["nausea", "dizziness", "Hepatotoxicity", "Acute Kidney Injury"]
```
> **Why `key=str.lower` and NOT `key=str.lower()`?**
> `str.lower` hands the function to `sorted()` so Python can run `str.lower(item)` on each element. Adding `()` tries to execute it immediately with no string argument and crashes.

---

## 4. Clean Iteration Patterns

Avoid `for i in range(len(items)):`. Use built-in helpers instead:

### `enumerate()` — Index + Value (like SQL `ROW_NUMBER()`)
```python
for idx, event in enumerate(events, start=1):
    print(f"{idx}. {event}")
```

### `zip()` — Loop Over Two Lists in Parallel
```python
drugs = ["Aspirin", "Atorvastatin"]
doses = ["100mg", "20mg"]

for drug, dose in zip(drugs, doses):
    print(f"{drug}: {dose}")
```

### Unpacking (`*`)
```python
primary, *secondary = ["Hepatotoxicity", "Nausea", "Fatigue"]
# primary   -> "Hepatotoxicity"
# secondary -> ["Nausea", "Fatigue"]
```

### Never Modify a List While Looping Over It
Build a new filtered list using a **list comprehension** instead:
```python
valid_events = [e for e in events if e != "Unknown"]
```

---

## 5. Edge-Case Filtering & List Comprehensions

When cleaning messy data that may contain `None`, `""`, or whitespace-only strings (`"   "`):

```python
raw_reactions = ["  nausea ", "HEADACHE", None, "   ", "Nausea"]

cleaned = [
    r.strip().title()
    for r in (raw_reactions or [])
    if r and r.strip()
]
# -> ["Nausea", "Headache", "Nausea"]
```
**How `if r and r.strip()` works (Short-Circuiting):**
1. `r` checks that the value is not `None` or `""`. If `None`, Python stops immediately (prevents `None.strip()` crash).
2. `r.strip()` removes spaces and checks if any text remains. `"   "` becomes `""` (`False`) and is skipped.

---

## 6. Deduplicating While Preserving Order

### Option A: One-Liner (Simple deduplication)
```python
unique_reactions = list(dict.fromkeys(cleaned))
# -> ["Nausea", "Headache"]
```
*Turns items into unique dictionary keys (preserving order in Python 3.7+), then converts the keys back into a list.*

### Option B: `seen` Set (When you need extra logic inside the loop)
```python
seen = set()
unique_reactions = []

for r in cleaned:
    if r not in seen:
        seen.add(r)
        unique_reactions.append(r)
# -> ["Nausea", "Headache"]
```

---

## 7. Aliasing, Shallow Copy vs. Deep Copy

### Aliasing (No copy at all)
```python
a = ["Nausea", "Rash"]
b = a                  # Points to the SAME list in memory!
b.append("Fever")      # Also modifies 'a' -> ["Nausea", "Rash", "Fever"]
```

### Shallow Copy (`.copy()` or `[:]`)
Safe for **flat lists** of strings/numbers. **Dangerous for nested lists/dicts** because inner objects are still shared.
```python
flat_copy = a.copy()
```

### Deep Copy (`copy.deepcopy()`)
Creates a 100% independent clone—required for **nested lists or JSON/dict structures**.
```python
import copy

original_cases = [["Nausea", "Headache"], ["Rash"]]
updated_cases = copy.deepcopy(original_cases)
updated_cases[1].append("Hepatotoxicity")
# original_cases -> [["Nausea", "Headache"], ["Rash"]]
# updated_cases  -> [["Nausea", "Headache"], ["Rash", "Hepatotoxicity"]]
```

---

## 8. Performance & Big-O (SQL Parallel)

* **Membership check (`if x in my_list:`):** $O(n)$ — scans every item (**Full Table Scan**).
  * **Fix:** Convert reference lists (e.g., `ime_terms`) to a **`set`** for $O(1)$ instant lookup (**Index Lookup**).
* **Adding/removing at the end (`.append()`, `.pop()`):** $O(1)$ — instant.
* **Adding/removing at the start (`.insert(0, x)`, `.pop(0)`):** $O(n)$ — slow because every other element shifts.