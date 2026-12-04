#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, seated at the desk. Each day names the exact moves, how
long to hold or repeat them, and when in the workday to do them.
Every day ends with the same closer: eye rest plus a breathing reset.
"""

import os

PLAN = """7-DAY DESK-BREAK PLAN — 5 min/day, no equipment, seated at your desk. Move slowly; stop if it hurts. Every day ends the same way: look 20 feet away for 20s, then 4 slow breaths (in 4s, out 6s).

Mon 10:00 — NECK: chin tucks x10 (hold 3s); ear-to-shoulder stretch 20s each side; neck circles x5 each way.
Tue 11:00 — SHOULDERS: shoulder rolls x10 each way; squeeze shoulder blades 5s x10; arms wide chest opener 20s.
Wed 10:30 — SPINE: seated twist 20s each side; chair cat-cow x8; arms overhead stretch 20s.
Thu 15:00 — WRISTS & HANDS: prayer stretch 15s; wrist circles x10 each way; finger spreads x10; shake hands 20s.
Fri 10:00 — POSTURE: sit tall, chin tuck x10; elbows back, hold 5s x10; stand up, calf raises x10.
Sat 11:00 — HIPS & LEGS: seated march x20; ankle circles x10 each way; squeeze glutes 5s x10; hamstring stretch 20s each leg.
Sun 16:00 — FULL RESET: favourite move from each day, 30s each; breathe slowly x6. Repeat next week."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"Wrote /output/entry.txt ({len(PLAN)} characters)")


if __name__ == "__main__":
    main()
