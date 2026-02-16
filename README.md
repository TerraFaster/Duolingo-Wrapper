# Duolingo API Wrapper and Daily Bot

A lightweight Python wrapper around the Duolingo API plus an example bot that completes daily trainings (`daily_bot.py`). This project provides easy programmatic access to user/account data, courses, sections, units, rewards, and a small example that automates daily practice tasks.

Key goals:
- Provide a small, well-organized wrapper around Duolingo endpoints
- Ship a practical example bot that demonstrates the library's usage (`duolingo/examples/daily_bot.py`)
- Keep the codebase minimal and easy to extend for automation or data-collection tasks

Contents
--------
- `duolingo/` — core package modules:
  - `account_data.py` — account-specific data structures
  - `active_course.py` — active course handling
  - `course_section.py` — course section utilities
  - `course.py` — course-level objects
  - `metrics.py` — metrics/telemetry helpers
  - `reward_item.py` — reward item representation
  - `reward.py` — reward handling
  - `section_unit.py` — section/unit helpers
  - `unit_level.py` — unit/level helpers
  - `user.py` — main user/session interactions
  - `constants/` — small enums and constants used by the package
- `duolingo/examples/` — runnable examples demonstrating common workflows
  - `daily_bot.py` — example bot that completes daily trainings
  - `claim_chest.py`, `get_daily_quests_rewards_info.py`, `send_metrics.py` — other small examples

Requirements
------------
- Python 3.8+ (recommended)
- No external dependencies required by the core library unless an example explicitly imports one. If required, the example will document any extra dependencies.

Installation
------------
Clone the repository and install in editable mode:

```bash
git clone https://github.com/TerraFaster/Duolingo-Wrapper.git
cd duolingo
python -m pip install -e .
```

If you prefer not to install, you can clone the repository and create your own script that imports from the `duolingo` package directly.

Running the example bot
-----------------------
The easiest way to see the project in action is to run the `daily_bot.py` example. It demonstrates authorizing by auth_token and cookies, iterating available trainings, and performing the daily practice routine.

On first launch, config.json will be created in the project root. Fill in your Duolingo session cookies and auth token to add your account. Also in config.json you can configure how much lessons per day bot should complete and some other settings.

```bash
python -m duolingo.examples.daily_bot
```

Examples
--------
- `duolingo/examples/daily_bot.py` — automates the daily training flow. Use it as a reference implementation for automation tasks.
- `duolingo/examples/claim_chest.py` — demonstrates reward/chest claiming flows.
- `duolingo/examples/get_daily_quests_rewards_info.py` — fetches daily quests and rewards information.

API surface (high-level)
------------------------
This project exposes a set of small modules that map to common Duolingo concepts: `User`, `Course`, `Section`, `Unit`, and `Reward` — each module is intended to be straightforward and focused. Inspect `duolingo/` modules for details and available methods.

Troubleshooting
---------------
- Sometimes duolingo API can block your IP address for a short time so you will need to wait a bit before running the bot again. THIS ONLY BLOCK API REQUESTS FOR SOME TIME FROM YOUR IP ADDRESS, NOT YOUR ACCOUNT.

License
-------
This project is licensed under the GNU General Public License v3.0. See the LICENSE file for details.

Acknowledgements
----------------
This project is a small, community-style wrapper and example bot intended for educational and automation experiments only.
