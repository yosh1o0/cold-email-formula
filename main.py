"""Write a reusable cold email formula to entry.txt."""

import os
from pathlib import Path

ENTRY = """SUBJECTS (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain_point}}
2. Saw {{trigger}} at {{company}} - worth a look?
3. {{result}} without {{usual_cost}}

OPENER:
Hi {{first_name}} - noticed {{specific_observation}} at {{company}}. Most {{role}}s tell us {{pain_point}} quietly eats {{time_or_money}} every week.

PITCH:
{{Product}} helps {{audience}} {{outcome}} by {{mechanism}}. {{Customer}} used it to {{proof_with_number}}.

CALL TO ACTION:
Open to a 15-minute look on {{day}}? If timing is bad, I can send a 2-minute demo instead - your call.

- {{sender}}, {{title}}

FOLLOW-UP (day 3):
Subject: Re: {{subject}}
{{first_name}}, floating this up: want the 2-minute demo, or should I close the loop? Either answer helps.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
