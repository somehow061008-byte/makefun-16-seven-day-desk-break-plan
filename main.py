# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY = """5 minutes a day, no equipment. Move slowly, never force a stretch; stop if you feel pain, numbness or dizziness.
Every day ends the same: look 20 feet away 20 seconds, then 4 slow breaths.
Day 1 — neck and eyes, morning: roll shoulders back 10 times; turn head left and right, hold each side 10 seconds.
Day 2 — shoulders, before lunch: shrug, hold 5 seconds, release, 5 times; squeeze shoulder blades, hold 5 seconds, 5 times.
Day 3 — back, afternoon: stand, hands on hips, arch back, hold 5 seconds, 5 times; reach overhead, hold 10 seconds.
Day 4 — eyes and breathing, morning: blink 10 times; look 20 feet away 20 seconds; breathe in 4, out 6, 4 times.
Day 5 — hips and legs, afternoon: march in place 30 seconds; sit and stand from your chair slowly, 5 times.
Day 6 — posture, before lunch: sit tall, tuck chin, hold 10 seconds, 3 times; roll wrists and ankles 10 circles.
Day 7 — end of day: repeat your favourite move for 2 minutes, then stretch overhead and take 4 slow breaths."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
