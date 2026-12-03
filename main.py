import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = (
    "Seven 5-Minute Desk Breaks, No Equipment, No Excuses\n"
    "Mon: eye reset - 5 rounds of staring at the farthest thing in the room for 20 seconds, blinking slowly between rounds, screen dark.\n"
    "Tue: neck release - 5 slow turns, ear toward each shoulder, 3 easy breaths each side, never pulling.\n"
    "Wed: stand up, reach overhead on a slow inhale, then 10 shoulder rolls back while sitting tall again.\n"
    "Thu: wrist care - shake the hands loose for 20 seconds, then press palms together gently for 5 breaths.\n"
    "Fri: walk one full loop of the floor, arms swinging, taking the long way back to the chair.\n"
    "Sat: seated twist - turn gently right, 3 breaths, then left, 3 breaths, hands resting on the chair back, no forcing.\n"
    "Sun: box breathing, screen off - in 4, hold 4, out 4, hold 4, five rounds, then one long exhale before the week starts again.\n"
    "All of it stoppable the second anything pulls, all of it done before the kettle boils - which is the actual timer."
)
assert 1 <= len(entry) <= 1000, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
