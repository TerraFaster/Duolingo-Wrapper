import random
import time
import os
import json
import sys

from datetime import datetime, timedelta
from duolingo import User, Metrics


CONFIG_FILE = "config.json"


def create_example_config():
    """Create default config file and terminate program."""
    example_config = {
        "accounts": [
            {
                "name": "example_account",
                "auth_token": "PASTE_YOUR_AUTH_TOKEN_HERE",
                "cookie": "PASTE_YOUR_COOKIE_HERE"
            }
        ],
        "settings": {
            "lessons_per_day": {
                "min": 5,
                "max": 8
            },
            "lesson_time": {
                "base_seconds": 180,
                "extra_random_even_seconds_min": 6,
                "extra_random_even_seconds_max": 13
            },
            "process_window_hours": {
                "start": 9,
                "end": 18
            }
        }
    }

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(example_config, f, indent=4)

    print("\n[!] config.json created. Fill it and run again.\n")
    sys.exit(0)


def load_config():
    """Load and minimally validate config structure."""
    if not os.path.exists(CONFIG_FILE):
        create_example_config()

    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        config = json.load(f)

    if "accounts" not in config or not config["accounts"]:
        print("[!] No accounts defined in config.json")
        sys.exit(1)

    if "settings" not in config:
        print("[!] 'settings' section missing in config.json")
        sys.exit(1)

    return config


def create_users(accounts_data):
    """Instantiate User objects from config."""
    users = []

    for acc in accounts_data:
        try:
            user = User(
                auth_token=acc["auth_token"],
                cookie=acc["cookie"]
            )
            users.append(user)
        except KeyError:
            print(f"[!] Invalid account format: {acc}")
            continue

    if not users:
        print("[!] No valid accounts loaded.")
        sys.exit(1)

    return users


def calculate_lesson_time(settings):
    """
    Calculate simulated lesson duration.
    Adds small random variation to avoid fixed timing pattern.
    """
    base = settings["lesson_time"]["base_seconds"]
    extra_min = settings["lesson_time"]["extra_random_even_seconds_min"]
    extra_max = settings["lesson_time"]["extra_random_even_seconds_max"]

    return base + (random.randint(extra_min, extra_max) * 2)


def get_next_process_time(settings):
    """
    Schedule next run inside configured daily hour window.
    """
    start_hour = settings["process_window_hours"]["start"]
    end_hour = settings["process_window_hours"]["end"]

    return datetime.now().replace(
        hour=random.randint(start_hour, end_hour),
        minute=random.randint(0, 59),
        second=random.randint(0, 59),
        microsecond=random.randint(0, 999999)
    )


def process(users, settings):
    os.system("cls" if os.name == "nt" else "clear")

    print(
        f"[{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}] "
        "Processing accounts..."
        "\n--------------------------------------------"
    )

    total_lessons_number = 0
    total_lessons_time = 0

    lessons_min = settings["lessons_per_day"]["min"]
    lessons_max = settings["lessons_per_day"]["max"]

    for user in users:
        lessons_number = random.randint(lessons_min, lessons_max)
        lessons_time = 0

        for _ in range(lessons_number):
            lesson_time = calculate_lesson_time(settings)
            lessons_time += lesson_time
            total_lessons_time += lesson_time

            # You can replace this with user.complete_story() 
            #   if you want to simulate story completion instead of regular lessons
            user.complete_training()

            # Send simulated metrics to approximate realistic behavior
            user.send_metrics(
                Metrics.eighty_accuracy_lessons(1),
                Metrics.neinety_accuracy_lessons(1),
                Metrics.perfect_accuracy_lessons(1),
                Metrics.seconds_spent_learning(lesson_time),
                Metrics.speak_challenges(random.randint(1, 3)),
                Metrics.listen_challenges(random.randint(1, 3)),
                Metrics.ten_correct_in_a_row(1),
                Metrics.five_correct_in_a_row(1)
            )

        # Send daily summary-type metrics
        user.send_metrics(
            Metrics.quests(random.randint(2, 3)),
            Metrics.extend_streak(1)
        )

        total_lessons_number += lessons_number
        total_lessons_time += lessons_time

        print(
            f"\n{user.user_name} processed "
            f"[{lessons_number} lessons for "
            f"{round(lessons_time / 60, 2)} min.]"
        )

    print(
        "\n--------------------------------------------"
        f"[{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}] "
        "All accounts were processed."
        f"\nOverall {total_lessons_number} lessons "
        f"for {round(total_lessons_time / 60, 2)} min.]"
    )


def main():
    config = load_config()
    users = create_users(config["accounts"])
    settings = config["settings"]

    next_process_date = get_next_process_time(settings)

    while True:
        if datetime.now() >= next_process_date:
            process(users, settings)

            # Schedule next run for the next day inside configured window
            next_process_date = (
                next_process_date + timedelta(days=1)
            )
            next_process_date = next_process_date.replace(
                hour=random.randint(
                    settings["process_window_hours"]["start"],
                    settings["process_window_hours"]["end"]
                ),
                minute=random.randint(0, 59),
                second=random.randint(0, 59),
                microsecond=random.randint(0, 999999)
            )

            print(f"\nNext processing date: {next_process_date}")

        else:
            time.sleep(60)


if __name__ == "__main__":
    main()
