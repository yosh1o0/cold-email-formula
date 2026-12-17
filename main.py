"""Write a reusable cold email formula to entry.txt."""

import os
from pathlib import Path

ENTRY = """SUBJECTS (pick one):
1. {{first_name}}, one idea for {{company}}'s {{pain_point}}
2. After {{trigger}}: worth fixing {{pain_point}}?
3. {{result}} without {{usual_cost}}

OPENER:
Hi {{first_name}} - saw {{specific_observation}} at {{company}}. Teams like yours usually lose {{time_or_money}} to {{pain_point}} before anyone notices.

PITCH:
{{Product}} helps {{audience}} {{outcome}} by {{mechanism}} - no {{usual_hassle}}. {{Customer}} got {{proof_with_number}} in {{timeframe}}.

CALL TO ACTION:
Worth a 15-minute look {{day}} at {{time}}? Reply 'send' and I'll share a 2-minute demo instead.

- {{sender}}, {{title}}
P.S. Wrong person? Point me to whoever owns {{pain_point}} and I'll owe you one.

FOLLOW-UP (day 3):
Subject: Re: {{subject}}
{{first_name}}, should I send the 2-minute demo, or close the loop? A one-word reply works either way.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
