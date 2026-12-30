# CS50P Week 04: Libraries

Lecture practice scripts and Problem Set 4 solutions covering standard library modules (`random`, `statistics`, `sys`), third-party packages (`emoji`, `pyfiglet`, `inflect`, `requests`), and API requests in Python.

## Repository Structure
- `problem_set04/` — CS50P Problem Set 4 solutions:
  - `emojize.py` — Converts emoji codes and aliases (e.g., `:thumbs_up:`) into Unicode emojis using the `emoji` library.
  - `figlet.py` — Renders user text in ASCII art fonts using `pyfiglet` and command-line arguments.
  - `adieu.py` — Formats a list of names into a grammatically correct farewell using `inflect`.
  - `game.py` — Implements a number-guessing game with `random` and input validation.
  - `professor.py` — Generates a 10-question addition quiz with three tries per problem.
  -   - `bitcoin.py` — Fetches live Bitcoin prices via the CoinCap API using `requests` and calculates total cost.

## Requirements
Install the third-party libraries used in this week's scripts:
```bash
pip install emoji pyfiglet inflect requests
```

## How to Run
```bash
python3 problem_set04/emojize.py
```

## Example Output
```text
Input: :1st_place_medal:
Output: 🥇
```

