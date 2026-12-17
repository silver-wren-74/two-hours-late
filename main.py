import os

# Revision vs judge order (on-scenario text > funniest > relatable >
# original > believable): named boss Ms. Hart, exact count (11 snoozes),
# second actor (the alarm itself emails the boss -- social consequence),
# twist ending is an action (arriving with donuts, asking her to act
# surprised), not a static apology. 23 words, under the 25-word cap.
LINE = (
    "Ms. Hart, my alarm snoozed itself 11 times, then emailed you "
    "'working from home' \u2014 I'm in the lift with donuts, please act surprised."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
