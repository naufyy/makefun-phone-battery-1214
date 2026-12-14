import os

ENTRY = (
    "You set five alarms, snoozed through four, and spent my last "
    "3% Googling whether snoozing is unhealthy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
