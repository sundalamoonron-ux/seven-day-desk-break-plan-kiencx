#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, seated at the desk. Each day names the exact moves, how
long to hold or repeat them, and the time of day to do them.
Safety comes first: move slowly, never force a stretch, and stop
if anything hurts. Every day ends the same way: eye rest plus a
slow breathing reset.
"""

import os

PLAN = """7-DAY DESK-BREAK PLAN — 5 min a day, no equipment, at your desk. Move slowly; never bounce or force; stop if anything hurts or tingles. Every day ends the same way: look 20 feet away 20s, then 4 slow breaths (in 4s, out 6s).

Mon 10:00 — NECK (undoes screen hunch): chin tucks x10 (hold 3s); ear-to-shoulder 20s each side; neck circles x5 each way.
Tue 11:00 — SHOULDERS: rolls x10 each way; blade squeeze 5s x10; arms wide, chest opener 20s.
Wed 10:30 — SPINE: seated twist 20s each side; chair cat-cow x8; overhead reach 20s.
Thu 15:00 — WRISTS & HANDS: prayer stretch 15s; wrist circles x10 each way; finger spreads x10; shake hands 20s.
Fri 10:00 — POSTURE: sit tall, chin tuck x10; elbows back, hold 5s x10; stand up, calf raises x10.
Sat 11:00 — HIPS & LEGS: seated march x20; ankle circles x10 each way; squeeze glutes 5s x10; hamstring stretch 20s each leg.
Sun 16:00 — FULL RESET: favourite move from each day, 30s each; slow breaths x6. Repeat next week; week 2: add 5s to every hold."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"Wrote /output/entry.txt ({len(PLAN)} characters)")


if __name__ == "__main__":
    main()
