"""Draw Wichtel pairs and print one personal link per person.

Run: uv run generate.py
Nothing is written to disk. The assignment exists only in the printed links.
"""

import base64
import json
import random

BASE_URL = "https://thmswrnr.github.io/wichteln/"
NAMES = ["anja", "andreas", "christian", "alex", "lars", "niki", "thomas"]


def draw(names: list[str]) -> dict[str, str]:
    while True:
        receivers = names[:]
        random.shuffle(receivers)
        if all(g != r for g, r in zip(names, receivers)):
            return dict(zip(names, receivers))


def encode(giver: str, receiver: str) -> str:
    raw = json.dumps({"g": giver, "r": receiver}).encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")


if __name__ == "__main__":
    for giver, receiver in draw(NAMES).items():
        print(f"{giver}: {BASE_URL}?d={encode(giver, receiver)}")
