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




