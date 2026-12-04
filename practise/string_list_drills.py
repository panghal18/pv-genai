# Given:
# raw_reactions = ["  nausea ", "HEADACHE", "Nausea", "  dizziness", "hepatotoxicity ", "HEADACHE  ", None, "    "]
# Write a Python script to strip whitespace, convert each reaction to Title Case, remove duplicates (preserving order), 
# and print both the cleaned list and the total unique count.

raw_reactions = ["  nausea ", "HEADACHE", "Nausea", "  dizziness", "hepatotoxicity ", "HEADACHE  ", None, "    "]

cleaned_reactions = [ reaction.strip().title() for reaction in (raw_reactions or []) if reaction and reaction.strip()]
seen = set()
final_reactions = []
for reaction in cleaned_reactions:
    if not reaction:
        continue
    if reaction not in seen:
        seen.add(reaction)
        final_reactions.append(reaction)
print(final_reactions)
print(f"Total unique reactions: {len(final_reactions)}")

#OR

raw_reactions = ["  nausea ", "HEADACHE", "Nausea", "  dizziness", "hepatotoxicity ", "HEADACHE  ", None, "    "]

cleaned_reactions = [ reaction.strip().title() for reaction in (raw_reactions or []) if reaction and reaction.strip()]
final_reactions =list(dict.fromkeys(cleaned_reactions))




# You are given a semicolon-separated string of reported adverse reactions (case_text) and a reference list of Important Medical Event terms (ime_terms):
# Python
# case_text = "nausea; ACUTE KIDNEY INJURY ; headache;  hepatotoxicity; dizziness; acute kidney injury "
# ime_terms = ["hepatotoxicity", "acute kidney injury", "anaphylaxis"]
# Write a Python script that cleans and deduplicates the reactions from case_text (preserving their original order, ignoring case differences, extra whitespace, blank entries, and potential None values) and outputs two lists in Title Case:
# unique_reactions: all unique reactions found in case_text.
# serious_flags: only the unique reactions that match a term in ime_terms (case-insensitively).

case_text = "nausea; ACUTE KIDNEY INJURY ; headache;  hepatotoxicity; dizziness; acute kidney injury "
ime_terms = ["hepatotoxicity", "acute kidney injury", "anaphylaxis"]
ime_lookup = { term.strip().lower() for term in (ime_terms or []) if term and term.strip()}
unique_reactions = []
serious_flags = []
seen = set()

for raw_term in (case_text or "").split(";"):
    cleaned_lower = raw_term.strip().lower()
    if cleaned_lower != "" and cleaned_lower not in seen:
        display_term = cleaned_lower.title()
        seen.add(cleaned_lower)
        unique_reactions.append(display_term)
        if cleaned_lower in ime_lookup:
            serious_flags.append(display_term)
print(unique_reactions)
print(serious_flags)

# Question 1: Slicing, Sorting & enumerate()
# You have a list of reported adverse events in the order they were logged:
# Python
# events = ["dizziness", "Hepatotoxicity", "nausea", "Acute Kidney Injury", "rash"]
# Your Task:
# Print the first and last event using indexing.
# Create a new list top_3 containing only the first 3 events using slicing.
# Create a new alphabetically sorted list sorted_events (ignoring uppercase/lowercase differences) without modifying the original events list.
# Loop through sorted_events using enumerate() (starting at 1) and print a numbered list.
# Expected Output:
# Plaintext
# First: dizziness | Last: rash
# Top 3: ['dizziness', 'Hepatotoxicity', 'nausea']
# 1. Acute Kidney Injury
# 2. dizziness
# 3. Hepatotoxicity
# 4. nausea
# 5. rash

events = ["dizziness", "Hepatotoxicity", "nausea", "Acute Kidney Injury", "rash"]
print(f"First: {events[0]} | Last: {events[-1]}")
top_3 = events[0:3]
print(f"Top 3: {top_3}")
sorted_events = sorted(events, key=str.lower)
for idx,event in enumerate(sorted_events, start=1):
    print(f"{idx}. {event}")

# Question 3: Avoiding the Shallow Copy Trap
# You have a nested list representing two PV cases and their reactions:
# Python
# original_cases = [["Nausea", "Headache"], ["Rash"]]
# Your Task:
# Create a completely independent copy called updated_cases so that modifying an inner list does not affect original_cases.
# Append "Hepatotoxicity" to the second case (["Rash"]) inside updated_cases.
# Print both original_cases and updated_cases to verify original_cases is untouched.
# Expected Output:
# Plaintext
# Original: [['Nausea', 'Headache'], ['Rash']]
# Updated:  [['Nausea', 'Headache'], ['Rash', 'Hepatotoxicity']]
import copy 
original_cases = [["Nausea", "Headache"], ["Rash"]]
updated_cases = copy.deepcopy(original_cases)
updated_cases[1].append("Hepatotoxicity")
print(updated_cases)
print(original_cases)

# Question 3 (Lists Mastery): Multi-Case Batch Summary
#
# Given a nested list of cases, where each item is a list of reaction strings,
# an empty list [], or None:
#
# cases = [
#     ["  nausea ", "HEADACHE"],
#     ["Hepatotoxicity", "nausea", "  fatigue "],
#     [],
#     None,
#     ["RASH", "Dizziness", "Nausea"],
# ]
#
# Write a Python script that:
# 1. Loops through `cases` using `enumerate(..., start=1)`:
#    - Cleans each reaction (strips whitespace and converts to Title Case).
#    - Safely handles empty lists ([]) and None without crashing.
#    - Prints each case on one line using `", ".join(...)`, or prints
#      "No reactions reported" if the case has no valid reactions.
# 2. Collects every cleaned reaction across all cases into one flat list
#    called `all_reactions` (keep duplicates).
# 3. Sorts `all_reactions` alphabetically using `sorted(...)` and prints:
#    - Total reaction count
#    - First 3 sorted reactions (using slicing `[:3]`)
#    - Last sorted reaction (using `[-1]`, safely guarded if empty)
#
# Expected Output:
# Case 1: Nausea, Headache
# Case 2: Hepatotoxicity, Nausea, Fatigue
# Case 3: No reactions reported
# Case 4: No reactions reported
# Case 5: Rash, Dizziness, Nausea
#
# Total reactions: 8
# First 3 sorted: ['Dizziness', 'Fatigue', 'Headache']
# Last sorted: Rash

cases = [
    ["  nausea ", "HEADACHE"],
    ["Hepatotoxicity", "nausea", "  fatigue "],
    [],
    None,
    ["RASH", "Dizziness", "Nausea"],
]
all_reactions =[]
# Write your solution below:
for idx,case in enumerate(cases or [],start=1):
    case_reactions=[]
    for reaction in case or []:
        if not reaction:
            continue
        display_reaction = reaction.strip().title()
        if display_reaction:
            case_reactions.append(display_reaction)
            all_reactions.append(display_reaction)
    if case_reactions:
        print(f"Case {idx}: {", ".join(case_reactions)}")
    else:
        print(f"Case {idx}: No reactions reported")
print(f"\nTotal reactions: {len(all_reactions)}")
sorted_reactions = sorted(all_reactions,key=str.lower)
print(f"First 3 sorted: {sorted_reactions[:3]}")
if sorted_reactions:
    print(f"Last sorted: {sorted_reactions[-1]}")
else:
    print("Last sorted: None")

#Another better solution

cases = [
    ["  nausea ", "HEADACHE"],
    ["Hepatotoxicity", "nausea", "  fatigue "],
    [],
    None,
    ["RASH", "Dizziness", "Nausea"],
]

all_reactions = []

for idx, case in enumerate(cases or [], start=1):
    case_reactions = [
        reaction.strip().title()
        for reaction in (case or [])
        if reaction and reaction.strip()
    ]
    all_reactions.extend(case_reactions)

    summary = ", ".join(case_reactions) if case_reactions else "No reactions reported"
    print(f"Case {idx}: {summary}")

sorted_reactions = sorted(all_reactions, key=str.lower)
last_reaction = sorted_reactions[-1] if sorted_reactions else "None"

print(f"\nTotal reactions: {len(all_reactions)}")
print(f"First 3 sorted: {sorted_reactions[:3]}")
print(f"Last sorted: {last_reaction}")


