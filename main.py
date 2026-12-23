"""Make.fun entry: "The Funniest One-Line Excuse for Being Late Because
Your Cat Sat on Your Shoes".

Mechanism: deadpan escalation + specific detail. Every other entry will
say the cat took the shoes hostage and demand treats or rescue ("send
help", "ransom: treats") - the generic hostage joke the whole field
will flood with. This one never asks for rescue: the cat is not
demanding anything, it is sitting, staring, judging - and the narrator
has already lost. Two concrete details from the brief do the work:
the unblinking stare recast as a broken promise ("like I broke last
night's promise", criterion 4's "promises made the night before") and
a named meeting being missed ("The 9 AM standup is a casualty",
criterion 4's "a meeting being missed"). "Casualty" is the deadpan
punchline: the standup did not get postponed, it died. The line still
reads as a real text to a boss (criterion 5), opens with the apology
("Sorry, I'm late"), and stays specific and relatable (criterion 3)
instead of a generic cat joke. One hundred twenty-nine characters,
twenty-seven words, all plain ASCII.
"""

import os

LINE = "Sorry, I'm late - my cat is sitting on my shoes, staring at me like I broke last night's promise. The 9 AM standup is a casualty."

# Gate: entry must be 1-159 chars.
if not 1 <= len(LINE) <= 159:
    raise ValueError(f"entry length {len(LINE)} outside 1-159 chars")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
